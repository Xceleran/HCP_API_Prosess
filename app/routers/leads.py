from fastapi import APIRouter, Query
from app.hcp_client import hcp_request

router = APIRouter(prefix="/leads", tags=["Leads"])


@router.get("")
async def list_leads(
    page: int | None = Query(None),
    page_size: int | None = Query(None),
):
    params = {}
    if page is not None:
        params["page"] = page
    if page_size is not None:
        params["page_size"] = page_size
    return await hcp_request("GET", "/leads", params=params or None)


@router.get("/{lead_id}")
async def get_lead(lead_id: str):
    return await hcp_request("GET", f"/leads/{lead_id}")


@router.post("")
async def create_lead(body: dict):
    return await hcp_request("POST", "/leads", json_body=body)
