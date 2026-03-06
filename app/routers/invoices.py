from fastapi import APIRouter, Query
from app.hcp_client import hcp_request

router = APIRouter(prefix="/invoices", tags=["Invoices"])


@router.get("")
async def list_invoices(
    page: int | None = Query(None),
    page_size: int | None = Query(None),
):
    params = {}
    if page is not None:
        params["page"] = page
    if page_size is not None:
        params["page_size"] = page_size
    return await hcp_request("GET", "/invoices", params=params or None)
