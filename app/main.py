from fastapi import FastAPI
from app.routers import (
    customers,
    jobs,
    estimates,
    invoices,
    leads,
    employees,
    schedule_windows,
    tags,
    checklists,
    pricebook,
    webhooks,
)

app = FastAPI(
    title="HouseCallPro API Wrapper",
    description="FastAPI proxy for all HouseCallPro API endpoints with webhook receiver",
    version="1.0.0",
)

app.include_router(customers.router)
app.include_router(jobs.router)
app.include_router(estimates.router)
app.include_router(invoices.router)
app.include_router(leads.router)
app.include_router(employees.router)
app.include_router(schedule_windows.router)
app.include_router(tags.router)
app.include_router(checklists.router)
app.include_router(pricebook.router)
app.include_router(webhooks.router)


@app.get("/", tags=["Health"])
async def health():
    return {"status": "ok", "service": "HouseCallPro API Wrapper"}
