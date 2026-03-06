from fastapi import APIRouter, Query
from app.hcp_client import hcp_request

router = APIRouter(prefix="/pricebook", tags=["Pricebook"])


# --- Categories ---

@router.get("/categories")
async def list_pricebook_categories(
    page: int | None = Query(None),
    page_size: int | None = Query(None),
):
    params = {}
    if page is not None:
        params["page"] = page
    if page_size is not None:
        params["page_size"] = page_size
    return await hcp_request("GET", "/pricebook/categories", params=params or None)


@router.get("/categories/{category_id}")
async def get_pricebook_category(category_id: str):
    return await hcp_request("GET", f"/pricebook/categories/{category_id}")


@router.post("/categories")
async def create_pricebook_category(body: dict):
    return await hcp_request("POST", "/pricebook/categories", json_body=body)


@router.put("/categories/{category_id}")
async def update_pricebook_category(category_id: str, body: dict):
    return await hcp_request("PUT", f"/pricebook/categories/{category_id}", json_body=body)


@router.delete("/categories/{category_id}")
async def delete_pricebook_category(category_id: str):
    return await hcp_request("DELETE", f"/pricebook/categories/{category_id}")


# --- Items (Services & Materials) ---

@router.get("/items")
async def list_pricebook_items(
    page: int | None = Query(None),
    page_size: int | None = Query(None),
    category_id: str | None = Query(None, description="Filter by category ID"),
    kind: str | None = Query(None, description="Filter by kind: service, material"),
):
    params = {}
    if page is not None:
        params["page"] = page
    if page_size is not None:
        params["page_size"] = page_size
    if category_id is not None:
        params["category_id"] = category_id
    if kind is not None:
        params["kind"] = kind
    return await hcp_request("GET", "/pricebook/items", params=params or None)


@router.get("/items/{item_id}")
async def get_pricebook_item(item_id: str):
    return await hcp_request("GET", f"/pricebook/items/{item_id}")


@router.post("/items")
async def create_pricebook_item(body: dict):
    return await hcp_request("POST", "/pricebook/items", json_body=body)


@router.put("/items/{item_id}")
async def update_pricebook_item(item_id: str, body: dict):
    return await hcp_request("PUT", f"/pricebook/items/{item_id}", json_body=body)


@router.delete("/items/{item_id}")
async def delete_pricebook_item(item_id: str):
    return await hcp_request("DELETE", f"/pricebook/items/{item_id}")
