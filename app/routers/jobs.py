from fastapi import APIRouter, Query
from app.hcp_client import hcp_request

router = APIRouter(prefix="/jobs", tags=["Jobs"])


# --- Jobs ---

@router.get("")
async def list_jobs(
    page: int | None = Query(None),
    page_size: int | None = Query(None),
    work_status: str | None = Query(None, description="Filter by work status: scheduled, in progress, complete, needs scheduling, unfinished"),
    customer_id: str | None = Query(None, description="Filter by customer ID"),
    employee_id: str | None = Query(None, description="Filter by assigned employee ID"),
):
    params = {}
    if page is not None:
        params["page"] = page
    if page_size is not None:
        params["page_size"] = page_size
    if work_status is not None:
        params["work_status[]"] = work_status
    if customer_id is not None:
        params["customer_id"] = customer_id
    if employee_id is not None:
        params["employee_ids[]"] = employee_id
    return await hcp_request("GET", "/jobs", params=params or None)


@router.get("/{job_id}")
async def get_job(job_id: str):
    return await hcp_request("GET", f"/jobs/{job_id}")


@router.post("")
async def create_job(body: dict):
    return await hcp_request("POST", "/jobs", json_body=body)


# --- Job Schedule ---

@router.put("/{job_id}/schedule")
async def update_job_schedule(job_id: str, body: dict):
    return await hcp_request("PUT", f"/jobs/{job_id}/schedule", json_body=body)


@router.delete("/{job_id}/schedule")
async def delete_job_schedule(job_id: str):
    return await hcp_request("DELETE", f"/jobs/{job_id}/schedule")


# --- Job Appointments ---

@router.get("/{job_id}/appointments")
async def list_job_appointments(job_id: str):
    return await hcp_request("GET", f"/jobs/{job_id}/appointments")


@router.post("/{job_id}/appointments")
async def create_job_appointment(job_id: str, body: dict):
    return await hcp_request("POST", f"/jobs/{job_id}/appointments", json_body=body)


@router.put("/{job_id}/appointments/{appointment_id}")
async def update_job_appointment(job_id: str, appointment_id: str, body: dict):
    return await hcp_request("PUT", f"/jobs/{job_id}/appointments/{appointment_id}", json_body=body)


@router.delete("/{job_id}/appointments/{appointment_id}")
async def delete_job_appointment(job_id: str, appointment_id: str):
    return await hcp_request("DELETE", f"/jobs/{job_id}/appointments/{appointment_id}")


# --- Job Line Items ---

@router.post("/{job_id}/line_items")
async def create_job_line_item(job_id: str, body: dict):
    return await hcp_request("POST", f"/jobs/{job_id}/line_items", json_body=body)


@router.put("/{job_id}/line_items/{line_item_id}")
async def update_job_line_item(job_id: str, line_item_id: str, body: dict):
    return await hcp_request("PUT", f"/jobs/{job_id}/line_items/{line_item_id}", json_body=body)


@router.put("/{job_id}/line_items")
async def bulk_update_job_line_items(job_id: str, body: dict):
    return await hcp_request("PUT", f"/jobs/{job_id}/line_items", json_body=body)


@router.delete("/{job_id}/line_items/{line_item_id}")
async def delete_job_line_item(job_id: str, line_item_id: str):
    return await hcp_request("DELETE", f"/jobs/{job_id}/line_items/{line_item_id}")


# --- Job Notes ---

@router.post("/{job_id}/notes")
async def create_job_note(job_id: str, body: dict):
    return await hcp_request("POST", f"/jobs/{job_id}/notes", json_body=body)


@router.delete("/{job_id}/notes/{note_id}")
async def delete_job_note(job_id: str, note_id: str):
    return await hcp_request("DELETE", f"/jobs/{job_id}/notes/{note_id}")


# --- Job Tags ---

@router.post("/{job_id}/tags")
async def create_job_tag(job_id: str, body: dict):
    return await hcp_request("POST", f"/jobs/{job_id}/tags", json_body=body)


@router.delete("/{job_id}/tags/{tag_id}")
async def delete_job_tag(job_id: str, tag_id: str):
    return await hcp_request("DELETE", f"/jobs/{job_id}/tags/{tag_id}")


# --- Job Attachments ---

@router.post("/{job_id}/attachments")
async def create_job_attachment(job_id: str, body: dict):
    return await hcp_request("POST", f"/jobs/{job_id}/attachments", json_body=body)


# --- Job Links ---

@router.post("/{job_id}/links")
async def create_job_link(job_id: str, body: dict):
    return await hcp_request("POST", f"/jobs/{job_id}/links", json_body=body)


# --- Job Dispatch ---

@router.post("/{job_id}/dispatch")
async def dispatch_job(job_id: str, body: dict):
    return await hcp_request("POST", f"/jobs/{job_id}/dispatch", json_body=body)


# --- Job Invoices ---

@router.get("/{job_id}/invoices")
async def list_job_invoices(job_id: str):
    return await hcp_request("GET", f"/jobs/{job_id}/invoices")
