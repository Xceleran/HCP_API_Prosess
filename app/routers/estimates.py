from fastapi import APIRouter, Query
from app.hcp_client import hcp_request

router = APIRouter(prefix="/estimates", tags=["Estimates"])


@router.get("")
async def list_estimates(
    page: int | None = Query(None),
    page_size: int | None = Query(None),
):
    params = {}
    if page is not None:
        params["page"] = page
    if page_size is not None:
        params["page_size"] = page_size
    return await hcp_request("GET", "/estimates", params=params or None)


@router.get("/{estimate_id}")
async def get_estimate(estimate_id: str):
    return await hcp_request("GET", f"/estimates/{estimate_id}")


@router.post("")
async def create_estimate(body: dict):
    return await hcp_request("POST", "/estimates", json_body=body)


# --- Estimate Option Schedule ---

@router.put("/{estimate_id}/options/{option_id}/schedule")
async def update_estimate_option_schedule(estimate_id: str, option_id: str, body: dict):
    return await hcp_request("PUT", f"/estimates/{estimate_id}/options/{option_id}/schedule", json_body=body)


# --- Estimate Option Notes ---

@router.post("/{estimate_id}/options/{option_id}/notes")
async def create_estimate_option_note(estimate_id: str, option_id: str, body: dict):
    return await hcp_request("POST", f"/estimates/{estimate_id}/options/{option_id}/notes", json_body=body)


@router.delete("/{estimate_id}/options/{option_id}/notes/{note_id}")
async def delete_estimate_option_note(estimate_id: str, option_id: str, note_id: str):
    return await hcp_request("DELETE", f"/estimates/{estimate_id}/options/{option_id}/notes/{note_id}")


# --- Estimate Option Attachments ---

@router.post("/{estimate_id}/options/{option_id}/attachments")
async def create_estimate_option_attachment(estimate_id: str, option_id: str, body: dict):
    return await hcp_request("POST", f"/estimates/{estimate_id}/options/{option_id}/attachments", json_body=body)


# --- Estimate Option Links ---

@router.post("/{estimate_id}/options/{option_id}/links")
async def create_estimate_option_link(estimate_id: str, option_id: str, body: dict):
    return await hcp_request("POST", f"/estimates/{estimate_id}/options/{option_id}/links", json_body=body)
