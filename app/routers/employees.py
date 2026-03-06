from fastapi import APIRouter
from app.hcp_client import hcp_request

router = APIRouter(prefix="/employees", tags=["Employees"])


@router.get("")
async def list_employees():
    return await hcp_request("GET", "/employees")
