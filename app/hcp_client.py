import httpx
from fastapi import HTTPException
from app.config import HCP_API_KEY, HCP_BASE_URL


async def hcp_request(
    method: str,
    path: str,
    params: dict | None = None,
    json_body: dict | None = None,
):
    headers = {
        "Authorization": f"Bearer {HCP_API_KEY}",
        "Content-Type": "application/json",
    }
    url = f"{HCP_BASE_URL}{path}"

    async with httpx.AsyncClient(timeout=30.0) as client:
        response = await client.request(
            method=method,
            url=url,
            headers=headers,
            params=params,
            json=json_body,
        )

    if response.status_code == 429:
        raise HTTPException(status_code=429, detail="HCP rate limit exceeded. Try again later.")

    if response.status_code >= 400:
        raise HTTPException(
            status_code=response.status_code,
            detail=response.text,
        )

    if response.status_code == 204:
        return {"success": True}

    return response.json()
