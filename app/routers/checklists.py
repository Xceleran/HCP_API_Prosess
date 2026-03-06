from fastapi import APIRouter, Query
from app.hcp_client import hcp_request

router = APIRouter(prefix="/checklists", tags=["Checklists"])


@router.get("")
async def list_checklists(
    job_id: str | None = Query(None, description="Filter by job ID (e.g. job_xxx)"),
    estimate_id: str | None = Query(None, description="Filter by estimate ID (e.g. est_xxx)"),
    page: int | None = Query(None),
    page_size: int | None = Query(None),
):
    params = {}
    if job_id is not None:
        params["job_uuids[]"] = job_id
    if estimate_id is not None:
        params["estimate_uuids[]"] = estimate_id
    if page is not None:
        params["page"] = page
    if page_size is not None:
        params["page_size"] = page_size
    return await hcp_request("GET", "/checklists", params=params or None)
