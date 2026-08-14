# Inventory API

A FastAPI-based product inventory management service backed by SQLite and SQLAlchemy.

## Overview

Inventory API is a lightweight REST application for managing a product catalog. It exposes endpoints to list products, retrieve individual products by UUID, and create new products. The service uses a Clean Architecture layering pattern (routers → services → repositories → ORM models) and runs on an SQLite database seeded with sample data on startup.

## Prerequisites

- Python 3.12 or later
- A Python virtual environment (`venv`)

## Installation

```bash
# Create and activate a virtual environment
python3 -m venv .venv
source .venv/bin/activate

# Install dependencies
pip install fastapi uvicorn sqlalchemy pydantic

# Start the development server
uvicorn app.main:app --reload
```

The server listens on `http://localhost:8000`.

## Configuration

All configuration is currently inline in the core module:

| Setting | Value | Description |
|---------|-------|-------------|
| Database URL | `sqlite:///inventory.db` | SQLite file path (absolute by default) |
| Check same thread | `False` | Required for SQLite with multiple sessions |

No `.env` file is used at this time. Environment-specific configuration (database URL, host/port) is not yet parameterized through settings.

## Usage

Start the server, then interact with the API:

```bash
# List all products
curl http://localhost:8000/products/

# Create a new product
curl -X POST http://localhost:8000/products/ \
  -H "Content-Type: application/json" \
  -d '{"name": "Webcam", "price": 59.99, "stock": 50}'

# Get interactive API docs at http://localhost:8000/docs
```

## Project Structure

```
app/
├── main.py               # FastAPI app entry point
├── core/
│   ├── db.py             # SQLAlchemy engine, Base, SessionLocal
│   └── seed.py           # Database initialization + sample data
└── products/
    ├── models.py         # SQLAlchemy ORM model (ProductModel)
    ├── schemas.py        # Pydantic DTOs (ProductCreate, ProductRead)
    ├── repository.py     # Data access layer (ProductRepository)
    ├── service.py        # Business logic layer
    └── router.py         # API route definitions (APIRouter)
inventory.db              # SQLite database file (created on first run)
```

See [`docs/architecture.md`](docs/architecture.md) for a detailed system overview.

## Testing

No automated tests exist yet. To manually verify the API, start the server and use `curl` or the Swagger UI at `/docs`.

## Contributing

See [`CONTRIBUTING.md`](CONTRIBUTING.md) for guidelines on how to contribute to this project.

## License

[Add your license here]