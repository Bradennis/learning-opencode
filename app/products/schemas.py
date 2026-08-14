"""Pydantic schemas for the product API contract."""

from pydantic import BaseModel


class ProductCreate(BaseModel):
    """Input schema for creating a new product.

    Fields:
        name: Required product name.
        price: Required product price (float).
        stock: Optional initial stock quantity (defaults to 0).
    """
    name: str
    price: float
    stock: int = 0


class ProductRead(BaseModel):
    """Output schema returned for a product.

    Fields:
        id: Server-assigned UUID (string).
        name: Product name.
        price: Product price.
        stock: Current stock quantity.
    """
    id: str
    name: str
    price: float
    stock: int