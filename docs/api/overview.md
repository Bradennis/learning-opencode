# API Overview

This document supplements the auto-generated OpenAPI schema (available at `/docs` when the server is running) with conventions and details not captured in the schema itself.

## Base URL

All endpoints are relative to the server's root:

```
http://<host>:<port>/
```

There is no versioning prefix (e.g., `/v1/`) at this time.

## Authentication

**No authentication is implemented.** All endpoints are publicly accessible without an API key, token, or session.

This is acceptable for a local development service. If the API becomes exposed, authentication should be added (see Architecture Decision Records for planned decisions).

## Authorization

**No authorization or RBAC is implemented.** There are no role-based access controls or permission checks on any endpoint.

## Endpoints

The API exposes a single domain — **products** — with three endpoints:

| Method | Path | Description |
|--------|------|-------------|
| `GET` | `/products/` | List all products |
| `GET` | `/products/{product_id}` | Retrieve a single product by UUID |
| `POST` | `/products/` | Create a new product |

See the interactive OpenAPI schema (`/docs`) for request/response types and automatic examples.

## Request Conventions

### Content-Type

`POST` requests must set the `Content-Type` header to `application/json`.

### Input Schema — Create Product

```json
{
  "name": "string (required)",
  "price": 0.00,
  "stock": 0
}
```

| Field | Type | Required | Default | Description |
|-------|------|----------|---------|-------------|
| `name` | `string` | Yes | — | Product name. No length limit defined at the schema level. |
| `price` | `number (float)` | Yes | — | Product price. Must be a positive number (enforced by API contract, not validated here). |
| `stock` | `integer` | No | `0` | Initial stock quantity. |

## Response Conventions

### Success Response Shape

All successful responses return JSON bodies matching the defined Pydantic schemas. No wrapping envelope or metadata is added.

**Product (`ProductRead`):**

```json
{
  "id": "550e8400-e29b-41d4-a716-446655440000",
  "name": "Wireless Mouse",
  "price": 29.99,
  "stock": 150
}
```

**List of products:**

```json
[
  { "id": "550e8400-...", "name": "Wireless Mouse", "price": 29.99, "stock": 150 },
  { "id": "7c9e6679-...", "name": "Mechanical Keyboard", "price": 89.50, "stock": 75 }
]
```

### Error Response Shape

FastAPI's default validation errors and `HTTPException` errors are returned as:

| Status | Meaning | Body |
|--------|---------|------|
| `422` | Validation error — missing/invalid fields | `{"detail": [{"loc": [...], "msg": "...", "type": "..."}]}` |
| `404` | Not found — product ID does not exist | `{"detail": "Product not found"}` |

The `422` response follows the standard Pydantic/Starlette validation error format with a `detail` array containing error objects describing each failed field.

## Pagination, Filtering, and Sorting

**Not implemented.** The `GET /products/` endpoint returns all products at once with no pagination, filtering, or sorting parameters.

## Rate Limiting

**Not implemented.** There are no rate limits or throttling configured at this time.

## ID Format

All product IDs are UUIDs (`uuid4`) generated server-side on creation. Clients should never supply an ID when creating a product — it is assigned automatically.

## Database Notes

- The application uses **SQLite** as the backend database.
- The database file (`inventory.db`) is created automatically on the first run.
- On startup, if the `products` table is empty, 5 sample products are seeded. If the table already contains data, seeding is skipped.
- There are **no Alembic migrations** — the schema is created via SQLAlchemy's `metadata.create_all()` on each startup.