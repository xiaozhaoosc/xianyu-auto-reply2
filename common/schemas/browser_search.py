"""浏览器搜索内部 HTTP 请求和各端的等待时限。"""
from __future__ import annotations

from pydantic import BaseModel, Field

INTERACTIVE_SEARCH_TIMEOUT = 75
COMPASS_SEARCH_TIMEOUT = 270
MOBILE_COMPASS_TIMEOUT = 22
FETCH_BY_ID_TIMEOUT = 180
FETCH_BY_SELLER_TIMEOUT = 600


class ItemBrowserSearchRequest(BaseModel):
    """使用调用用户的闲鱼账号搜索单页商品。"""

    user_id: int = Field(gt=0)
    keyword: str
    page: int = Field(1, ge=1)


class CompassBrowserSearchRequest(BaseModel):
    """实时搜索传账号主键，采集任务传归属于任务用户的账号标识。"""

    user_id: int = Field(gt=0)
    account_id: int | str
    keyword: str
    start_page: int = Field(1, ge=1, le=50)
    pages: int = Field(1, ge=1, le=10)
    page_size: int | None = Field(20, ge=1, le=50)
    fetch_detail: bool = True
    detail_limit: int = Field(20, ge=0, le=50)
    headless: bool | None = None
    timeout_seconds: int = Field(COMPASS_SEARCH_TIMEOUT, ge=1, le=COMPASS_SEARCH_TIMEOUT)


class FetchItemsByIdRequest(BaseModel):
    """按商品 ID 直接抓取详情；实时搜索传账号主键，采集传账号标识。"""

    user_id: int = Field(gt=0)
    account_id: int | str
    item_ids: list[str] = Field(..., min_length=1, max_length=20)
    headless: bool | None = None
    timeout_seconds: int = Field(FETCH_BY_ID_TIMEOUT, ge=1, le=FETCH_BY_ID_TIMEOUT)


class FetchItemsBySellerRequest(BaseModel):
    """按卖家 userId 抓取其主页商品，支持想要人数/浏览量筛选。"""

    user_id: int = Field(gt=0)
    account_id: int | str
    seller_user_ids: list[str] = Field(..., min_length=1, max_length=10)
    min_want_count: int = Field(0, ge=0)
    min_view_count: int = Field(0, ge=0)
    max_pages: int = Field(5, ge=1, le=20)
    headless: bool | None = None
    timeout_seconds: int = Field(FETCH_BY_SELLER_TIMEOUT, ge=1, le=FETCH_BY_SELLER_TIMEOUT)
