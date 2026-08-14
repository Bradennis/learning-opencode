"""Product service — business logic layer for product operations."""

from app.products.repository import ProductRepository
from app.products.schemas import ProductRead
from app.products.models import ProductModel


def _to_schema(product: ProductModel) -> ProductRead:
    """Convert an ORM model to a ProductRead schema."""
    return ProductRead(id=str(product.id), name=product.name, price=product.price, stock=product.stock)


def get_all_products(repo: ProductRepository) -> list[ProductRead]:
    """Return every product stored in the database as DTOs."""
    return [_to_schema(p) for p in repo.get_all()]


def get_product_by_id(repo: ProductRepository, product_id: str) -> ProductRead | None:
    """Retrieve a single product by UUID, or None if not found.

    Args:
        repo: Product repository with an active DB session.
        product_id: UUID string of the product to look up.

    Returns:
        A ProductRead DTO if found, otherwise None.
    """
    product = repo.get_by_id(product_id)
    if product is None:
        return None
    return _to_schema(product)


def create_product(repo: ProductRepository, name: str, price: float, stock: int = 0) -> ProductRead:
    """Create a new product record and return it as a DTO.

    The repository assigns a server-generated UUID for the primary key.

    Args:
        repo: Product repository with an active DB session.
        name: Product name.
        price: Product price.
        stock: Initial stock quantity (defaults to 0).

    Returns:
        A ProductRead DTO for the newly created product.
    """
    new_product = repo.create(name=name, price=price, stock=stock)
    return _to_schema(new_product)