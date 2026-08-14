"""Product API routes."""

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session, sessionmaker

from app.core.db import engine
from app.products import schemas, service
from app.products.repository import ProductRepository

router = APIRouter(prefix="/products", tags=["products"])


SessionLocal = sessionmaker(bind=engine, autocommit=False)


def get_db_session() -> Session:
    """Provide a database session for request handling."""
    session = SessionLocal()
    try:
        yield session
        session.commit()
    except Exception:
        session.rollback()
        raise
    finally:
        session.close()


def get_product_repo(session: Session = Depends(get_db_session)) -> ProductRepository:
    """Provide a product repository backed by the DB session."""
    return ProductRepository(session=session)


@router.get("/", response_model=list[schemas.ProductRead])
def list_products(repo: ProductRepository = Depends(get_product_repo)) -> list[schemas.ProductRead]:
    """List all products in the inventory.

    Returns every product currently stored in the database.
    No pagination or filtering is applied.

    Authentication: not required.
    """
    return service.get_all_products(repo)


@router.get("/{product_id}", response_model=schemas.ProductRead)
def get_product(
    product_id: str,
    repo: ProductRepository = Depends(get_product_repo),
) -> schemas.ProductRead:
    """Retrieve a single product by its UUID.

    Returns the product if it exists, or a 404 error if no product
    matches the provided ID.

    Authentication: not required.

    Possible responses:
    - `200 OK` — Product found and returned.
    - `404 Not Found` — No product with the given ID exists.
    """
    product = service.get_product_by_id(repo, product_id)
    if product is None:
        raise HTTPException(status_code=404, detail="Product not found")
    return product


@router.post("/", response_model=schemas.ProductRead, status_code=201)
def create_product(
    body: schemas.ProductCreate,
    repo: ProductRepository = Depends(get_product_repo),
) -> schemas.ProductRead:
    """Create a new product in the inventory.

    The server assigns a UUID primary key automatically. The request
    body must include `name` (string) and `price` (float); `stock`
    defaults to 0 if omitted.

    Authentication: not required.

    Possible responses:
    - `201 Created` — Product created successfully.
    - `422 Unprocessable Entity` — Validation error (missing or invalid fields).
    """
    return service.create_product(repo, name=body.name, price=body.price, stock=body.stock)