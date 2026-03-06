# HouseCallPro API Wrapper - Documentation

## Overview

FastAPI application that wraps all HouseCallPro (HCP) public API endpoints. It acts as a proxy layer, forwarding requests to `https://api.housecallpro.com` with your API key and returning JSON responses.

## Setup

### 1. Install dependencies
```bash
pip install -r requirements.txt
```

### 2. Configure .env
```
api_key_house_call_pro=YOUR_API_KEY_HERE
```

### 3. Run the server
```bash
uvicorn app.main:app --reload --port 8000
```

### 4. Access docs
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

---

## HCP API Summary

- **Base URL (upstream):** `https://api.housecallpro.com`
- **Auth:** Bearer token via `Authorization` header (API key from .env)
- **Rate Limit:** ~150 requests/min per account. Returns HTTP 429 when exceeded.
- **Pagination:** List endpoints return `next_page_url`. Follow it until null for all results.
- **Format:** JSON request and response bodies

---

## Query Parameters Usage Guide

Most list endpoints support pagination and some support search/filtering. Here's how to use them:

### Pagination
All list endpoints support `page` and `page_size`:
```
GET /customers?page=1&page_size=20
GET /jobs?page=2&page_size=50
```

### Search with `q` parameter
The `q` parameter performs a text search across relevant fields (name, email, phone, address, etc.):
```
# Search customers by name
GET /customers?q=Gary

# Search customers by email
GET /customers?q=gmail.com

# Search customers by phone
GET /customers?q=6105063947

# Search tags by name
GET /tags?q=priority

# Combine search with pagination
GET /customers?q=Gary&page=1&page_size=5
```

### Filtering
Some endpoints have specific filter parameters:
```
# Filter jobs by work status
GET /jobs?work_status=scheduled
GET /jobs?work_status=complete

# Filter jobs by customer
GET /jobs?customer_id=cus_xxx

# Filter jobs by assigned employee
GET /jobs?employee_id=pro_xxx

# Filter pricebook items by kind
GET /pricebook/items?kind=service

# Get checklists for a specific job (required)
GET /checklists?job_id=job_xxx

# Get checklists for a specific estimate (required)
GET /checklists?estimate_id=est_xxx
```

---

## API Endpoints Reference

### Health Check

| Method | Path | Description |
|--------|------|-------------|
| GET | `/` | Health check. Returns `{"status": "ok"}` |

---

### Customers

| Method | Path | Description |
|--------|------|-------------|
| GET | `/customers` | List all customers (paginated) |
| GET | `/customers/{customer_id}` | Get a single customer by ID |
| POST | `/customers` | Create a new customer |
| PUT | `/customers/{customer_id}` | Update an existing customer |

**GET /customers** - List Customers

Query params:
- `page` (int, optional) - Page number
- `page_size` (int, optional) - Results per page
- `q` (string, optional) - Search query (searches name, email, phone, address)

Returns:
```json
{
  "page": 1,
  "page_size": 10,
  "total_pages": 5,
  "total_items": 48,
  "customers": [
    {
      "id": "cus_xxx",
      "first_name": "John",
      "last_name": "Doe",
      "email": "john@example.com",
      "mobile_number": "5551234567",
      "home_number": null,
      "work_number": null,
      "company": "Acme Inc",
      "notifications_enabled": true,
      "tags": [],
      "addresses": [...],
      "lead_source": null,
      "notes": null,
      "created_at": "2024-01-15T10:30:00Z",
      "updated_at": "2024-06-20T14:22:00Z"
    }
  ]
}
```

**GET /customers/{customer_id}** - Get Single Customer

Returns: Full customer object with all fields including addresses.

**POST /customers** - Create Customer

Request body:
```json
{
  "customer": {
    "first_name": "John",
    "last_name": "Doe",
    "email": "john@example.com",
    "mobile_number": "5551234567",
    "company": "Acme Inc",
    "notifications_enabled": true,
    "tags": ["vip"]
  }
}
```

Returns: Created customer object.

**PUT /customers/{customer_id}** - Update Customer

Request body: Same structure as create, with only the fields you want to update.

Returns: Updated customer object.

---

### Customer Addresses

| Method | Path | Description |
|--------|------|-------------|
| GET | `/customers/{customer_id}/addresses` | List all addresses for a customer |
| GET | `/customers/{customer_id}/addresses/{address_id}` | Get a specific address |
| POST | `/customers/{customer_id}/addresses` | Add an address to a customer |

**POST /customers/{customer_id}/addresses** - Create Address

Request body:
```json
{
  "address": {
    "street": "123 Main St",
    "street_line_2": "Apt 4B",
    "city": "Springfield",
    "state": "IL",
    "zip": "62704",
    "country": "US"
  }
}
```

Returns: Created address object.

---

### Jobs

| Method | Path | Description |
|--------|------|-------------|
| GET | `/jobs` | List all jobs (paginated) |
| GET | `/jobs/{job_id}` | Get a single job by ID |
| POST | `/jobs` | Create a new job |

**GET /jobs** - List Jobs

Query params:
- `page` (int, optional) - Page number
- `page_size` (int, optional) - Results per page
- `work_status` (string, optional) - Filter: `scheduled`, `in progress`, `complete`, `needs scheduling`, `unfinished`
- `customer_id` (string, optional) - Filter by customer ID
- `employee_id` (string, optional) - Filter by assigned employee ID

Returns:
```json
{
  "page": 1,
  "page_size": 10,
  "total_pages": 20,
  "total_items": 195,
  "jobs": [
    {
      "id": "job_xxx",
      "invoice_number": "1042",
      "description": "HVAC repair",
      "customer": { "id": "cus_xxx", ... },
      "address": { ... },
      "work_status": "scheduled",
      "work_timestamps": { ... },
      "schedule": {
        "scheduled_start": "2024-06-25T09:00:00Z",
        "scheduled_end": "2024-06-25T12:00:00Z",
        "arrival_window": 60
      },
      "assigned_employees": [...],
      "line_items": [...],
      "tags": [],
      "notes": [],
      "total_amount": 250.00,
      "outstanding_balance": 250.00,
      "lead_source": null,
      "created_at": "2024-06-20T08:00:00Z",
      "updated_at": "2024-06-20T08:00:00Z"
    }
  ]
}
```

**GET /jobs/{job_id}** - Get Single Job

Returns: Full job object with all nested data (customer, address, line items, notes, schedule, etc.).

**POST /jobs** - Create Job

Request body:
```json
{
  "job": {
    "customer_id": "cus_xxx",
    "address_id": "adr_xxx",
    "description": "Fix leaky faucet",
    "lead_source": "website",
    "tags": ["plumbing"]
  }
}
```

Returns: Created job object. Requires an existing customer_id and address_id.

---

### Job Schedule

| Method | Path | Description |
|--------|------|-------------|
| PUT | `/jobs/{job_id}/schedule` | Set/update a job's schedule (single-appointment jobs only) |
| DELETE | `/jobs/{job_id}/schedule` | Remove the schedule from a job |

**PUT /jobs/{job_id}/schedule** - Update Schedule

Request body:
```json
{
  "schedule": {
    "scheduled_start": "2024-06-25T09:00:00Z",
    "scheduled_end": "2024-06-25T12:00:00Z",
    "arrival_window": 60,
    "notify_customer": true
  }
}
```

**DELETE /jobs/{job_id}/schedule** - Delete Schedule

Removes the scheduled date/time from a job. Returns 204 No Content on success.

---

### Job Appointments

For multi-day or multi-appointment jobs.

| Method | Path | Description |
|--------|------|-------------|
| GET | `/jobs/{job_id}/appointments` | List all appointments for a job |
| POST | `/jobs/{job_id}/appointments` | Create a new appointment on a job |
| PUT | `/jobs/{job_id}/appointments/{appointment_id}` | Update an appointment |
| DELETE | `/jobs/{job_id}/appointments/{appointment_id}` | Delete an appointment |

**POST /jobs/{job_id}/appointments** - Create Appointment

Request body:
```json
{
  "appointment": {
    "scheduled_start": "2024-06-26T09:00:00Z",
    "scheduled_end": "2024-06-26T11:00:00Z",
    "arrival_window": 30,
    "dispatched_employees": ["pro_xxx"]
  }
}
```

---

### Job Line Items

| Method | Path | Description |
|--------|------|-------------|
| POST | `/jobs/{job_id}/line_items` | Add a line item to a job |
| PUT | `/jobs/{job_id}/line_items/{line_item_id}` | Update a single line item |
| PUT | `/jobs/{job_id}/line_items` | Bulk update all line items on a job |
| DELETE | `/jobs/{job_id}/line_items/{line_item_id}` | Delete a line item |

**POST /jobs/{job_id}/line_items** - Create Line Item

Request body:
```json
{
  "line_item": {
    "name": "Labor - 2 hours",
    "description": "Repair work",
    "unit_price": 150.00,
    "quantity": 2,
    "kind": "service"
  }
}
```

**PUT /jobs/{job_id}/line_items** - Bulk Update Line Items

Request body:
```json
{
  "line_items": [
    { "id": "li_xxx", "name": "Updated item", "unit_price": 200.00, "quantity": 1 }
  ]
}
```

---

### Job Notes

| Method | Path | Description |
|--------|------|-------------|
| POST | `/jobs/{job_id}/notes` | Add a note to a job |
| DELETE | `/jobs/{job_id}/notes/{note_id}` | Delete a note from a job |

**POST /jobs/{job_id}/notes** - Create Note

Request body:
```json
{
  "note": {
    "content": "Customer requested callback before arrival"
  }
}
```

---

### Job Tags

| Method | Path | Description |
|--------|------|-------------|
| POST | `/jobs/{job_id}/tags` | Add a tag to a job |
| DELETE | `/jobs/{job_id}/tags/{tag_id}` | Remove a tag from a job |

**POST /jobs/{job_id}/tags** - Create Tag

Request body:
```json
{
  "tag": {
    "name": "priority"
  }
}
```

---

### Job Attachments

| Method | Path | Description |
|--------|------|-------------|
| POST | `/jobs/{job_id}/attachments` | Add an attachment to a job |

**POST /jobs/{job_id}/attachments** - Create Attachment

Request body:
```json
{
  "attachment": {
    "url": "https://example.com/photo.jpg",
    "description": "Before photo of the issue"
  }
}
```

---

### Job Links

| Method | Path | Description |
|--------|------|-------------|
| POST | `/jobs/{job_id}/links` | Create a link on a job |

Request body:
```json
{
  "link": {
    "url": "https://example.com/manual.pdf",
    "title": "Equipment manual"
  }
}
```

---

### Job Dispatch

| Method | Path | Description |
|--------|------|-------------|
| POST | `/jobs/{job_id}/dispatch` | Dispatch a job to employee(s) |

**POST /jobs/{job_id}/dispatch** - Dispatch Job

Request body:
```json
{
  "dispatched_employees": ["pro_xxx", "pro_yyy"]
}
```

Sends dispatch notification to the assigned employees.

---

### Job Invoices

| Method | Path | Description |
|--------|------|-------------|
| GET | `/jobs/{job_id}/invoices` | List all invoices attached to a job |

Returns: Array of invoice objects associated with the job.

---

### Estimates

| Method | Path | Description |
|--------|------|-------------|
| GET | `/estimates` | List all estimates (paginated) |
| GET | `/estimates/{estimate_id}` | Get a single estimate |
| POST | `/estimates` | Create a new estimate |

**GET /estimates** - List Estimates

Query params:
- `page` (int, optional) - Page number
- `page_size` (int, optional) - Results per page

Returns:
```json
{
  "page": 1,
  "page_size": 10,
  "total_pages": 3,
  "total_items": 25,
  "estimates": [
    {
      "id": "est_xxx",
      "estimate_number": "E-1001",
      "customer": { ... },
      "address": { ... },
      "status": "sent",
      "options": [...],
      "work_status": "needs_scheduling",
      "message": "Here is your estimate",
      "sent_at": "2024-06-20T10:00:00Z",
      "created_at": "2024-06-19T14:00:00Z"
    }
  ]
}
```

**POST /estimates** - Create Estimate

Request body:
```json
{
  "estimate": {
    "customer_id": "cus_xxx",
    "address_id": "adr_xxx",
    "message": "Estimate for your HVAC repair",
    "lead_source": "referral"
  }
}
```

---

### Estimate Options

| Method | Path | Description |
|--------|------|-------------|
| PUT | `/estimates/{estimate_id}/options/{option_id}/schedule` | Set schedule on an estimate option |
| POST | `/estimates/{estimate_id}/options/{option_id}/notes` | Add a note to an estimate option |
| DELETE | `/estimates/{estimate_id}/options/{option_id}/notes/{note_id}` | Delete a note from an estimate option |
| POST | `/estimates/{estimate_id}/options/{option_id}/attachments` | Add an attachment to an estimate option |
| POST | `/estimates/{estimate_id}/options/{option_id}/links` | Add a link to an estimate option |

---

### Invoices

| Method | Path | Description |
|--------|------|-------------|
| GET | `/invoices` | List all invoices (paginated) |

**GET /invoices** - List Invoices

Query params:
- `page` (int, optional) - Page number
- `page_size` (int, optional) - Results per page

Returns:
```json
{
  "page": 1,
  "page_size": 10,
  "total_pages": 10,
  "total_items": 95,
  "invoices": [
    {
      "id": "inv_xxx",
      "invoice_number": "1042",
      "job_id": "job_xxx",
      "customer": { ... },
      "status": "sent",
      "total_amount": 500.00,
      "paid_amount": 0.00,
      "outstanding_balance": 500.00,
      "due_date": "2024-07-20",
      "sent_at": "2024-06-20T10:00:00Z",
      "paid_at": null,
      "created_at": "2024-06-20T08:00:00Z"
    }
  ]
}
```

---

### Leads

| Method | Path | Description |
|--------|------|-------------|
| GET | `/leads` | List all leads (paginated) |
| GET | `/leads/{lead_id}` | Get a single lead |
| POST | `/leads` | Create a new lead |

**GET /leads** - List Leads

Query params:
- `page` (int, optional) - Page number
- `page_size` (int, optional) - Results per page

Returns: Paginated list of lead objects with customer info, status, source, and timestamps.

**POST /leads** - Create Lead

Request body:
```json
{
  "lead": {
    "customer_id": "cus_xxx",
    "source": "website",
    "description": "Interested in HVAC installation"
  }
}
```

---

### Employees

| Method | Path | Description |
|--------|------|-------------|
| GET | `/employees` | List all active employees |

**GET /employees** - List Employees

No query params.

Returns:
```json
{
  "page": 1,
  "page_size": 10,
  "total_pages": 1,
  "total_items": 2,
  "employees": [
    {
      "id": "pro_xxx",
      "first_name": "Gary",
      "last_name": "Rawding",
      "email": "gary@example.com",
      "mobile_number": "5551234567",
      "color_hex": "c0370c",
      "avatar_url": "https://...",
      "role": "admin",
      "tags": [],
      "permissions": {
        "can_add_and_edit_job": true,
        "can_be_booked_online": true,
        "can_see_customers": true,
        ...
      }
    }
  ]
}
```

---

### Schedule Windows

> **Note:** This endpoint may not be available on all HCP plans.

| Method | Path | Description |
|--------|------|-------------|
| GET | `/schedule_windows` | List business hours / bookable schedule windows |

**GET /schedule_windows** - List Schedule Windows

Returns: Array of schedule window objects defining available booking times.

---

### Tags (Standalone)

Manage tag definitions for your organization. These are the master tag records that can then be applied to jobs, customers, etc.

| Method | Path | Description |
|--------|------|-------------|
| GET | `/tags` | List/search all tags |
| POST | `/tags` | Create a new tag definition |
| PUT | `/tags/{tag_id}` | Update a tag definition |

**GET /tags** - List Tags

Query params:
- `page` (int, optional) - Page number
- `page_size` (int, optional) - Results per page
- `q` (string, optional) - Search query for tags

Returns: Paginated list of tag objects with id, name, and color.

**POST /tags** - Create Tag

Request body:
```json
{
  "tag": {
    "name": "VIP Customer",
    "color": "#ff5733"
  }
}
```

**PUT /tags/{tag_id}** - Update Tag

Request body:
```json
{
  "tag": {
    "name": "Updated Tag Name",
    "color": "#33ff57"
  }
}
```

---

### Checklists

| Method | Path | Description |
|--------|------|-------------|
| GET | `/checklists` | List checklists for a job or estimate |

**GET /checklists** - List Checklists

Requires at least one of `job_id` or `estimate_id`.

Query params:
- `job_id` (string, required*) - Filter by job ID (e.g., `job_xxx`)
- `estimate_id` (string, required*) - Filter by estimate ID (e.g., `est_xxx`)
- `page` (int, optional) - Page number
- `page_size` (int, optional) - Results per page

*At least one of `job_id` or `estimate_id` must be provided.

Example:
```
GET /checklists?job_id=job_ca80528363094765ad7ef1d3b4758a25
```

Returns:
```json
{
  "page": 1,
  "page_size": 10,
  "total_pages": 1,
  "total_items": 1,
  "checklists": [
    {
      "id": "chl_xxx",
      "title": "Post-Job Checklist",
      "job_uuid": "job_xxx",
      "estimate_uuid": null,
      "sections": [
        {
          "title": "",
          "order_index": 1,
          "items": [
            {
              "type": "checkbox",
              "title": "Did you complete the job as per estimate?",
              "required": true,
              "value": false
            },
            {
              "type": "text",
              "title": "Please enter any notes",
              "required": false,
              "value": null
            },
            {
              "type": "pass_flag_fail",
              "title": "Leave brochure at location",
              "required": true,
              "value": null
            }
          ]
        }
      ]
    }
  ]
}
```

---

### Pricebook

> **Note:** The Pricebook API is primarily for third-party partners. It may return 404 if not enabled for your account.

Manage your pricebook catalog — categories and items (services & materials).

#### Pricebook Categories

| Method | Path | Description |
|--------|------|-------------|
| GET | `/pricebook/categories` | List all pricebook categories |
| GET | `/pricebook/categories/{category_id}` | Get a single category |
| POST | `/pricebook/categories` | Create a new category |
| PUT | `/pricebook/categories/{category_id}` | Update a category |
| DELETE | `/pricebook/categories/{category_id}` | Delete a category |

**POST /pricebook/categories** - Create Category

Request body:
```json
{
  "category": {
    "name": "Plumbing Services"
  }
}
```

#### Pricebook Items

| Method | Path | Description |
|--------|------|-------------|
| GET | `/pricebook/items` | List all pricebook items |
| GET | `/pricebook/items/{item_id}` | Get a single item |
| POST | `/pricebook/items` | Create a new item |
| PUT | `/pricebook/items/{item_id}` | Update an item |
| DELETE | `/pricebook/items/{item_id}` | Delete an item |

**GET /pricebook/items** - List Items

Query params:
- `page` (int, optional) - Page number
- `page_size` (int, optional) - Results per page
- `category_id` (string, optional) - Filter by category
- `kind` (string, optional) - Filter by kind: `service` or `material`

**POST /pricebook/items** - Create Item

Request body:
```json
{
  "item": {
    "name": "Pipe Repair - 1 hour",
    "description": "Standard pipe repair labor",
    "unit_price": 150.00,
    "kind": "service",
    "category_id": "cat_xxx"
  }
}
```

---

## Webhooks

### Overview

HouseCallPro sends webhook events to notify your application of changes in real-time. This wrapper includes a webhook receiver that stores events in memory for inspection.

### Webhook Receiver Endpoints

| Method | Path | Description |
|--------|------|-------------|
| POST | `/webhooks/hcp` | Receives incoming HCP webhook events |
| GET | `/webhooks/events` | List recently received webhook events |
| DELETE | `/webhooks/events` | Clear all stored webhook events |

**POST /webhooks/hcp** - Receive Webhook

This is the URL you configure in HouseCallPro's webhook settings. Point your HCP webhook URL to:
```
https://your-server.com/webhooks/hcp
```

**GET /webhooks/events** - List Events

Query params:
- `event_type` (string, optional) - Filter by event type (e.g., `job.created`)
- `limit` (int, default 50) - Max events to return

Returns:
```json
{
  "events": [
    {
      "received_at": "2024-06-20T14:30:00Z",
      "event_type": "job.created",
      "payload": { ... full HCP webhook payload ... }
    }
  ],
  "total": 15
}
```

**DELETE /webhooks/events** - Clear Events

Clears all stored webhook events from memory. Returns `{"status": "cleared"}`.

### HCP Webhook Event Types

Below are all 43 webhook events HouseCallPro can send:

#### Customer Events
| Event | Trigger |
|-------|---------|
| `customer.created` | A new customer is created |
| `customer.updated` | A customer's details are modified |
| `customer.deleted` | A customer is deleted |

#### Job Events
| Event | Trigger |
|-------|---------|
| `job.created` | A new job is created |
| `job.updated` | A job's details are modified |
| `job.scheduled` | A job is given a scheduled date/time |
| `job.started` | A technician starts work on a job |
| `job.completed` | A job is marked as complete |
| `job.canceled` | A job is canceled |
| `job.deleted` | A job is deleted |
| `job.on_my_way` | A technician marks "on my way" for a job |
| `job.paid` | A job is fully paid |
| `job.appointment.scheduled` | An appointment is scheduled on a job |
| `job.appointment.rescheduled` | An appointment is rescheduled |
| `job.appointment.appointment_discarded` | An appointment is discarded |
| `job.appointment.appointment_pros_assigned` | Employees are assigned to an appointment |
| `job.appointment.appointment_pros_unassigned` | Employees are unassigned from an appointment |

#### Estimate Events
| Event | Trigger |
|-------|---------|
| `estimate.created` | A new estimate is created |
| `estimate.updated` | An estimate is modified |
| `estimate.sent` | An estimate is sent to the customer |
| `estimate.scheduled` | An estimate is given a scheduled date |
| `estimate.completed` | An estimate is marked complete |
| `estimate.on_my_way` | A tech marks "on my way" for an estimate |
| `estimate.copy_to_job` | An estimate is converted to a job |
| `estimate.option.created` | An option is added to an estimate |
| `estimate.option.approval_status_changed` | Customer approves/rejects an estimate option |

#### Invoice Events
| Event | Trigger |
|-------|---------|
| `invoice.created` | A new invoice is created |
| `invoice.sent` | An invoice is sent to the customer |
| `invoice.paid` | An invoice is fully paid |
| `invoice.canceled` | An invoice is canceled |
| `invoice.voided` | An invoice is voided |
| `invoice.amount_updated` | The invoice amount changes |
| `invoice.payment.succeeded` | A payment is successfully processed |
| `invoice.payment.failed` | A payment attempt fails |
| `invoice.refund.succeeded` | A refund is successfully processed |

#### Lead Events
| Event | Trigger |
|-------|---------|
| `lead.created` | A new lead is created |
| `lead.updated` | A lead is modified |
| `lead.converted` | A lead is converted to a job/estimate |
| `lead.lost` | A lead is marked as lost |
| `lead.deleted` | A lead is deleted |

#### Pro (Employee) Events
| Event | Trigger |
|-------|---------|
| `pro.created` | A new employee/pro is created |

---

## Project Structure

```
HCP_DATA_PROCESS/
├── app/
│   ├── __init__.py
│   ├── main.py               # FastAPI app, router registration
│   ├── config.py              # Loads .env, defines HCP_BASE_URL
│   ├── hcp_client.py          # Shared HTTP client for HCP API calls
│   └── routers/
│       ├── __init__.py
│       ├── customers.py       # Customer & address endpoints
│       ├── jobs.py            # Jobs, schedule, appointments, line items, notes, tags, attachments, links, dispatch, invoices
│       ├── estimates.py       # Estimates & estimate options
│       ├── invoices.py        # Invoice listing
│       ├── leads.py           # Leads
│       ├── employees.py       # Employees
│       ├── schedule_windows.py # Schedule windows
│       ├── tags.py            # Standalone tag management
│       ├── checklists.py      # Checklists
│       ├── pricebook.py       # Pricebook categories & items
│       └── webhooks.py        # Webhook receiver & event viewer
├── requirements.txt
├── .env                       # API key (not committed)
├── .gitignore
└── DOCUMENTATION.md           # This file
```

## Running in Production

```bash
uvicorn app.main:app --host 0.0.0.0 --port 8000
```

For webhooks to work, your server must be publicly accessible. Use a tool like ngrok for local development:
```bash
ngrok http 8000
# Then configure https://xxxx.ngrok.io/webhooks/hcp as your webhook URL in HCP
```

---

## Tested Endpoints Status

All GET endpoints were tested against live HCP API:

| Endpoint | Status | Notes |
|----------|--------|-------|
| `GET /` | PASS | Health check |
| `GET /customers` | PASS | 285 customers returned |
| `GET /customers/{id}` | PASS | Single customer returned |
| `GET /customers?q=Gary` | PASS | Search works, found 2 matches |
| `GET /customers/{id}/addresses` | PASS | 1 address returned |
| `GET /customers/{id}/addresses/{aid}` | PASS | Single address returned |
| `GET /jobs` | PASS | 33 jobs returned |
| `GET /jobs/{id}` | PASS | Single job with full details |
| `GET /jobs?work_status=complete` | PASS | Filter works correctly |
| `GET /jobs/{id}/appointments` | PASS | Appointments array returned |
| `GET /jobs/{id}/invoices` | PASS | Invoices array returned |
| `GET /estimates` | PASS | 0 estimates (none created yet) |
| `GET /invoices` | PASS | 33 invoices returned |
| `GET /leads` | PASS | 0 leads (none created yet) |
| `GET /employees` | PASS | 2 employees returned |
| `GET /tags` | PASS | 0 tags (none created yet) |
| `GET /checklists?job_id=xxx` | PASS | 1 checklist with sections/items |
| `GET /schedule_windows` | FAIL (404) | Not available on this account/plan |
| `GET /pricebook/categories` | FAIL (404) | Partner-only API, not enabled |
| `GET /pricebook/items` | FAIL (404) | Partner-only API, not enabled |
| `POST /webhooks/hcp` | PASS | Receives and stores events |
| `GET /webhooks/events` | PASS | Lists stored webhook events |
| `DELETE /webhooks/events` | PASS | Clears stored events |
