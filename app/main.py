"""FastAPI application entry point."""

from fastapi import FastAPI

from app.core.seed import seed_db
from app.products.router import router as products_router

app = FastAPI(title="Inventory API")

seed_db()

app.include_router(products_router)