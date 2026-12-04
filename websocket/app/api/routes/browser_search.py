"""接收 Backend-Web 发来的内部商品搜索和数据罗盘请求。"""
from fastapi import APIRouter, Depends, Request

from app.api.deps import require_internal_auth
from app.services.browser_search.execution import (
    fetch_items_by_id,
    fetch_items_by_seller,
    run_search,
    search_compass,
    search_items,
)
from common.schemas.browser_search import (
    INTERACTIVE_SEARCH_TIMEOUT,
    CompassBrowserSearchRequest,
    FetchItemsByIdRequest,
    FetchItemsBySellerRequest,
    ItemBrowserSearchRequest,
)
from common.schemas.common import ApiResponse

router = APIRouter(
    prefix="/internal/browser-search",
    tags=["internal"],
    dependencies=[Depends(require_internal_auth)],
)


@router.post("/items")
async def items(payload: ItemBrowserSearchRequest, request: Request) -> ApiResponse:
    """执行调用用户的单页商品搜索。"""
    return await run_search(request, lambda: search_items(payload), INTERACTIVE_SEARCH_TIMEOUT)


@router.post("/compass")
async def compass(payload: CompassBrowserSearchRequest, request: Request) -> ApiResponse:
    """执行数据罗盘实时搜索或采集任务的搜索。"""
    return await run_search(request, lambda: search_compass(payload), payload.timeout_seconds)


@router.post("/fetch-by-id")
async def fetch_by_id(payload: FetchItemsByIdRequest, request: Request) -> ApiResponse:
    """按商品 ID 直接抓取商品详情。"""
    return await run_search(request, lambda: fetch_items_by_id(payload), payload.timeout_seconds)


@router.post("/fetch-by-seller")
async def fetch_by_seller(payload: FetchItemsBySellerRequest, request: Request) -> ApiResponse:
    """按卖家 userId 抓取其主页商品列表。"""
    return await run_search(request, lambda: fetch_items_by_seller(payload), payload.timeout_seconds)
