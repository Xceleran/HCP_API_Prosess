from fastapi import APIRouter, Query
from app.hcp_client import hcp_request

router = APIRouter(prefix="/tags", tags=["Tags"])


@router.get("")
async def list_tags(
    page: int | None = Query(None),
    page_size: int | None = Query(None),
    q: str | None = Query(None, description="Search query for tags"),
):
    params = {}
    if page is not None:
        params["page"] = page
    if page_size is not None:
        params["page_size"] = page_size
    if q is not None:
        params["q"] = q
    return await hcp_request("GET", "/tags", params=params or None)


@router.post("")
async def create_tag(body: dict):
    return await hcp_request("POST", "/tags", json_body=body)


@router.put("/{tag_id}")
async def update_tag(tag_id: str, body: dict):
    return await hcp_request("PUT", f"/tags/{tag_id}", json_body=body)
