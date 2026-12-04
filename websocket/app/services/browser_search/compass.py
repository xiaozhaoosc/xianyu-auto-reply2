"""通过浏览器执行数据罗盘商品搜索并整理结果。"""
from __future__ import annotations

import asyncio
import json
from collections.abc import AsyncIterator
from contextlib import asynccontextmanager
from typing import Any
from urllib.parse import parse_qs, urlsplit

from loguru import logger
from playwright.async_api import Request, Response

from app.services.browser_search.browser import BrowserManager, browser_error_message
from app.services.browser_search.compass_detail import CompassDetailFetcher, GoofishCompassConfig
from app.services.browser_search.parser import ItemParser
from app.services.browser_search.slider_handler import SliderHandler
from common.utils.xianyu_utils import canonical_goofish_item_url


def find_search_items(payload: dict[str, Any]) -> list | None:
    """识别已知商品列表字段，区分空结果和响应结构不完整。"""
    keys = ("resultList", "itemList", "items", "list", "dataList")
    if isinstance(payload.get("resultList"), list):
        return payload["resultList"]
    values: list[dict | list] = [payload]
    while values:
        value = values.pop()
        if isinstance(value, list):
            values.extend(child for child in value if isinstance(child, (list, dict)))
            continue
        for key in keys:
            items = value.get(key)
            if isinstance(items, list):
                return items
        values.extend(child for child in value.values() if isinstance(child, (list, dict)))
    return None


class GoofishCompassService:
    """
    使用 Playwright 通过关键词搜索 Goofish，并可选抓取二级页面（商品详情）数据。
    """

    def __init__(
        self,
        *,
        cookie_value: str,
        config: GoofishCompassConfig | None = None,
    ) -> None:
        self.cookie_value = cookie_value
        self.config = config or GoofishCompassConfig()

        self.browser = BrowserManager()
        self.parser = ItemParser()
        self.slider_handler = SliderHandler()
        self.detail_fetcher = CompassDetailFetcher(self.browser, self.config, self.slider_handler)

        self._api_total_available: int | None = None
        self._has_next_page: bool | None = None

    @staticmethod
    def _is_search_api_response(response: Response) -> bool:
        """识别闲鱼商品搜索响应，忽略页面其他网络请求。"""
        url = urlsplit(response.url)
        return (
            url.scheme == "https"
            and url.hostname is not None
            and (url.hostname == "goofish.com" or url.hostname.endswith(".goofish.com"))
            and "idlemtopsearch" in url.path.lower()
            and response.request.method in {"GET", "POST"}
        )

    @asynccontextmanager
    async def _capture_responses(self, page_number: int) -> AsyncIterator[asyncio.Queue[Response]]:
        """在当前页面操作期间监听搜索响应。"""
        page = self.browser.page
        responses: asyncio.Queue[Response] = asyncio.Queue()
        started: set[Request] = set()

        def track(request: Request) -> None:
            started.add(request)

        def capture(response: Response) -> None:
            if (
                response.request in started
                and self._is_search_api_response(response)
                and self._matches_page(response, page_number)
            ):
                responses.put_nowait(response)

        page.on("request", track)
        page.on("response", capture)
        try:
            yield responses
        finally:
            page.remove_listener("response", capture)
            page.remove_listener("request", track)

    @staticmethod
    def _matches_page(response: Response, page_number: int) -> bool:
        """通过请求中的页码排除上一页迟到的响应，兼容不携带页码的请求。"""
        params = parse_qs(urlsplit(response.url).query)
        raw_data = params.get("data", [""])[0]
        if not raw_data and response.request.method == "POST":
            post_data = response.request.post_data or ""
            raw_data = parse_qs(post_data).get("data", [post_data])[0]
        try:
            data = json.loads(raw_data) if raw_data else {}
        except (ValueError, RecursionError):
            data = {}
        if isinstance(data, dict):
            requested_page = data.get("pageNumber")
            if requested_page is not None:
                return str(requested_page) == str(page_number)
        return True

    async def _read_page(self, responses: asyncio.Queue[Response]) -> list[dict[str, Any]]:
        """解析当前页。校验期间先收到失败响应时继续等待该页结果。"""
        last_error: RuntimeError | ValueError | None = None
        try:
            async with asyncio.timeout(8):
                while True:
                    response = await responses.get()
                    try:
                        return await self._parse_response(response)
                    except (RuntimeError, ValueError) as exc:
                        last_error = exc
        except TimeoutError as exc:
            if last_error is not None:
                raise last_error from exc
            raise RuntimeError("未收到闲鱼搜索结果，请确认账号登录状态后重试") from exc

    async def _parse_response(self, response: Response) -> list[dict[str, Any]]:
        """校验闲鱼响应并提取商品与分页信息。"""
        if response.status != 200:
            raise RuntimeError(f"闲鱼搜索请求失败（HTTP {response.status}）")

        try:
            payload = await response.json()
        except json.JSONDecodeError as exc:
            raise ValueError("闲鱼搜索返回了无效响应") from exc
        if not isinstance(payload, dict):
            raise ValueError("闲鱼搜索返回了无效响应")
        statuses = payload.get("ret")
        if isinstance(statuses, list):
            errors = [str(status) for status in statuses if status and not str(status).startswith("SUCCESS")]
            if errors:
                raise RuntimeError("；".join(errors))

        data = payload.get("data")
        if not isinstance(data, dict):
            raise ValueError("闲鱼搜索响应缺少商品数据")
        for name in ("errorMsg", "error_message"):
            if data.get(name):
                raise RuntimeError(str(data[name]))
        items = find_search_items(data)
        if items is None:
            raise ValueError("闲鱼搜索响应缺少商品列表")
        parsed = await self.parser.parse_items_batch(items)
        if items and not parsed:
            raise ValueError("闲鱼返回的商品数据无法解析")

        result_info = data.get("resultInfo")
        if not isinstance(result_info, dict):
            result_info = {}
        for name in ("total", "totalResults", "totalCount", "total_count"):
            total = data.get(name, result_info.get(name))
            if isinstance(total, (int, str)) and str(total).isdigit():
                self._api_total_available = int(total)
                break
        has_next = result_info.get("hasNextPage")
        self._has_next_page = has_next if isinstance(has_next, bool) else None
        return parsed

    async def _next_page(self, page_number: int) -> list[dict[str, Any]]:
        """翻到下一页，按钮正常到达末页时返回空列表。"""
        if self._has_next_page is False:
            return []
        async with self._capture_responses(page_number) as responses:
            if not await self.browser.click_next_page():
                if self._has_next_page is True:
                    raise RuntimeError(f"闲鱼搜索还有结果，但无法打开第 {page_number} 页")
                return []
            items = await self._read_page(responses)
            logger.info("闲鱼商品搜索第 {} 页返回 {} 条", page_number, len(items))
            return items

    @staticmethod
    def _dedupe_items(items: list[dict[str, Any]]) -> list[dict[str, Any]]:
        seen: set[str] = set()
        deduped: list[dict[str, Any]] = []
        for item in items:
            item_id = str(item.get("item_id") or "")
            if not item_id or item_id in seen:
                continue
            seen.add(item_id)
            deduped.append(item)
        return deduped

    async def search(
        self,
        *,
        keyword: str,
        start_page: int = 1,
        pages: int = 1,
        page_size: int | None = 20,
        fetch_detail: bool = True,
        detail_limit: int = 20,
    ) -> dict[str, Any]:
        """搜索指定页数的商品，按请求抓取详情并返回原有结果字段。"""
        self._api_total_available = None
        self._has_next_page = None
        try:
            await self.browser.init_browser(headless=self.config.headless)
            await self.browser.set_cookies(self.cookie_value)
            await self.browser.navigate_to("https://www.goofish.com", timeout=self.config.navigation_timeout_ms)
            await self.browser.fill_search_input(keyword.strip())
            page = self.browser.page
            async with self._capture_responses(1) as responses:
                await page.locator('button[type="submit"]:visible').first.click(timeout=5000)
                if not await self.slider_handler.handle_verification(page=page, max_retries=5):
                    raise RuntimeError("滑块验证失败，请确认账号登录状态后重试")
                current_items = await self._read_page(responses)

            for page_number in range(2, start_page + 1):
                if not current_items:
                    break
                current_items = await self._next_page(page_number)

            items = []
            for page_number in range(start_page, start_page + pages):
                if not current_items:
                    break
                items.extend(self._dedupe_items(current_items)[:page_size])
                if page_number < start_page + pages - 1:
                    current_items = await self._next_page(page_number + 1)
            items = self._dedupe_items(items)

            # fetch details
            if fetch_detail and detail_limit > 0 and items:
                sem = asyncio.Semaphore(max(1, int(self.config.detail_concurrency)))

                async def guarded(item: dict[str, Any]) -> tuple[str, dict[str, Any]]:
                    item_id = str(item.get("item_id") or "")
                    async with sem:
                        try:
                            detail = await self.detail_fetcher.fetch(item)
                            return item_id, detail
                        except Exception as exc:
                            logger.exception("获取闲鱼商品 {} 详情失败", item_id)
                            return item_id, {"detail_error": browser_error_message(exc)[:255]}

                detail_targets = items[:detail_limit]
                pairs = await asyncio.gather(*(guarded(it) for it in detail_targets))
                detail_map = {item_id: detail for item_id, detail in pairs if item_id}

                for item in items:
                    item_id = str(item.get("item_id") or "")
                    detail = detail_map.get(item_id)
                    if detail:
                        item.update(detail)

            return {
                "items": items,
                "total": len(items),
                "total_available": self._api_total_available,
                "has_next_page": self._has_next_page if items else False,
                "is_real_data": True,
                "source": "playwright",
            }
        except Exception as exc:
            logger.exception("闲鱼浏览器搜索失败")
            return {"items": [], "total": 0, "error": browser_error_message(exc)}
        finally:
            await self.browser.close_browser()

    async def fetch_by_item_id(self, item_id: str) -> dict[str, Any]:
        """通过 item_id 直接抓取单个商品详情。"""
        item_id = str(item_id).strip()
        if not item_id:
            return {"error": "item_id 不能为空"}

        try:
            await self.browser.init_browser(headless=self.config.headless)
            await self.browser.set_cookies(self.cookie_value)
            await self.browser.navigate_to("https://www.goofish.com", timeout=self.config.navigation_timeout_ms)

            item_url = canonical_goofish_item_url(item_id)
            base_item = {"item_id": item_id, "item_url": item_url}

            detail = await self.detail_fetcher.fetch(base_item)

            if not detail or detail.get("detail_error"):
                return {
                    "error": (detail or {}).get("detail_error", "抓取失败"),
                    "item_id": item_id,
                    "item_url": item_url,
                }

            result = {"item_id": item_id, "item_url": item_url}
            for key in (
                "title", "price", "area", "seller_name", "main_image",
                "publish_time", "want_count", "view_count", "description",
            ):
                if detail.get(key) is not None:
                    result[key] = detail[key]
            return {"items": [result], "total": 1}

        except Exception as exc:
            logger.error("按ID采集失败: {}", exc)
            return {"error": browser_error_message(exc), "item_id": item_id}
        finally:
            await self.browser.close_browser()

    async def fetch_by_seller(
        self,
        seller_user_id: str,
        min_want_count: int = 0,
        min_view_count: int = 0,
        max_pages: int = 5,
    ) -> dict[str, Any]:
        """按卖家采集：访问卖家主页，从 DOM 提取商品列表，支持筛选条件。"""
        seller_user_id = str(seller_user_id).strip()
        if not seller_user_id:
            return {"items": [], "total": 0, "error": "卖家 userId 不能为空"}

        max_pages = max(1, min(int(max_pages), 20))

        try:
            await self.browser.init_browser(headless=self.config.headless)
            await self.browser.set_cookies(self.cookie_value)
            await self.browser.navigate_to("https://www.goofish.com", timeout=self.config.navigation_timeout_ms)

            # 访问卖家主页
            seller_url = f"https://www.goofish.com/personal?userId={seller_user_id}"
            await self.browser.navigate_to(seller_url, timeout=self.config.navigation_timeout_ms)
            await asyncio.sleep(3)

            # 处理验证码
            captcha_ok = await self.slider_handler.handle_verification(
                page=self.browser.page,
                max_retries=3,
            )
            if not captcha_ok:
                return {"items": [], "total": 0, "error": "滑块验证失败"}

            # 逐页采集
            all_items: list[dict[str, Any]] = []
            seen_ids: set[str] = set()

            for page_num in range(max_pages):
                page_items = await self._extract_items_from_page()
                for item in page_items:
                    item_id = str(item.get("item_id") or "")
                    if not item_id or item_id in seen_ids:
                        continue
                    seen_ids.add(item_id)

                    want = item.get("want_count") or 0
                    view = item.get("view_count") or 0

                    if min_want_count > 0 and want < min_want_count:
                        continue
                    if min_view_count > 0 and view < min_view_count:
                        continue

                    item["item_url"] = canonical_goofish_item_url(item_id)
                    all_items.append(item)

                if page_num < max_pages - 1:
                    has_more = await self._scroll_next_page()
                    if not has_more:
                        break

            return {"items": all_items, "total": len(all_items)}

        except Exception as exc:
            logger.error("按卖家采集失败: {}", exc)
            return {"items": [], "total": 0, "error": browser_error_message(exc)}
        finally:
            await self.browser.close_browser()

    async def _extract_items_from_page(self) -> list[dict[str, Any]]:
        """从当前页面 DOM 提取商品列表。"""
        if not self.browser.page:
            return []
        try:
            items = await self.browser.page.evaluate("""
                () => {
                    const results = [];
                    // 尝试多种选择器匹配商品卡片
                    const cards = document.querySelectorAll(
                        '[class*="item-card"], [class*="feed-item"], [class*="product-card"], [class*="goods-item"], a[href*="/item?id="]'
                    );
                    for (const card of cards) {
                        const titleEl = card.querySelector('[class*="title"], h3, h2, [class*="name"]');
                        const priceEl = card.querySelector('[class*="price"]');
                        const imgEl = card.querySelector('img[src*="img.alicdn"], img[src*="goofish"]');
                        const linkEl = card.closest('a[href*="/item?id="]') || card.querySelector('a[href*="/item?id="]');

                        let itemId = '';
                        if (linkEl) {
                            const href = linkEl.getAttribute('href') || '';
                            const match = href.match(/[?&]id=(\\d+)/);
                            if (match) itemId = match[1];
                        }

                        // 尝试提取想要数和浏览量
                        const statsText = card.innerText || '';
                        const wantMatch = statsText.match(/想要\\s*(\\d+)/);
                        const viewMatch = statsText.match(/浏览\\s*(\\d+)/);
                        const wantViewMatch = statsText.match(/(\\d+)\\s*想要.*?(\\d+)\\s*浏览/);

                        if (titleEl && itemId) {
                            results.push({
                                item_id: itemId,
                                title: (titleEl.innerText || '').trim().substring(0, 200),
                                price: (priceEl ? priceEl.innerText : '').replace(/[^\\d.]/g, ''),
                                main_image: imgEl ? imgEl.src : '',
                                want_count: wantViewMatch ? parseInt(wantViewMatch[1]) : (wantMatch ? parseInt(wantMatch[1]) : null),
                                view_count: wantViewMatch ? parseInt(wantViewMatch[2]) : (viewMatch ? parseInt(viewMatch[1]) : null),
                            });
                        }
                    }
                    return results;
                }
            """)
            return items or []
        except Exception as exc:
            logger.warning("从页面提取商品失败: {}", exc)
            return []

    async def _scroll_next_page(self) -> bool:
        """滚动页面加载更多，返回是否还有更多内容。"""
        if not self.browser.page:
            return False
        try:
            prev_height = await self.browser.page.evaluate("document.body.scrollHeight")
            await self.browser.page.evaluate("window.scrollTo(0, document.body.scrollHeight)")
            await asyncio.sleep(2)
            new_height = await self.browser.page.evaluate("document.body.scrollHeight")

            # 尝试点击"加载更多"按钮
            try:
                load_more = await self.browser.page.query_selector(
                    '[class*="load-more"], [class*="LoadMore"], button:has-text("加载更多"), button:has-text("查看更多")'
                )
                if load_more:
                    await load_more.click()
                    await asyncio.sleep(1.5)
            except Exception:
                pass

            return new_height > prev_height
        except Exception:
            return False
