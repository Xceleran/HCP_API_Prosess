from fastapi import APIRouter
from app.hcp_client import hcp_request

router = APIRouter(prefix="/schedule_windows", tags=["Schedule Windows"])


@router.get("")
async def list_schedule_windows():
    return await hcp_request("GET", "/schedule_windows")
