from fastapi import APIRouter, Query
from app.hcp_client import hcp_request

router = APIRouter(prefix="/customers", tags=["Customers"])


@router.get("")
async def list_customers(
    page: int | None = Query(None),
    page_size: int | None = Query(None),
    q: str | None = Query(None, description="Search query for customers"),
):
    params = {}
    if page is not None:
        params["page"] = page
    if page_size is not None:
        params["page_size"] = page_size
    if q is not None:
        params["q"] = q
    return await hcp_request("GET", "/customers", params=params or None)


@router.get("/{customer_id}")
async def get_customer(customer_id: str):
    return await hcp_request("GET", f"/customers/{customer_id}")


@router.post("")
async def create_customer(body: dict):
    return await hcp_request("POST", "/customers", json_body=body)


@router.put("/{customer_id}")
async def update_customer(customer_id: str, body: dict):
    return await hcp_request("PUT", f"/customers/{customer_id}", json_body=body)


# --- Customer Addresses ---

@router.get("/{customer_id}/addresses")
async def list_customer_addresses(customer_id: str):
    return await hcp_request("GET", f"/customers/{customer_id}/addresses")


@router.get("/{customer_id}/addresses/{address_id}")
async def get_customer_address(customer_id: str, address_id: str):
    return await hcp_request("GET", f"/customers/{customer_id}/addresses/{address_id}")


@router.post("/{customer_id}/addresses")
async def create_customer_address(customer_id: str, body: dict):
    return await hcp_request("POST", f"/customers/{customer_id}/addresses", json_body=body)
