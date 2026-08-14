"""Product repository — data access abstraction for the products domain."""

from collections.abc import Sequence

import sqlalchemy as sa
from sqlalchemy.orm import Session

from app.products.models import ProductModel


class ProductRepository:
    """Data-access layer for product entities.

    Wraps a SQLAlchemy session to provide CRUD operations on the
    ``products`` table without leaking ORM details into the service layer.
    """

    def __init__(self, session: Session) -> None:
        self.session = session

    def get_by_id(self, product_id: str) -> ProductModel | None:
        """Look up a product by its UUID primary key.

        Args:
            product_id: UUID string of the product.

        Returns:
            The ProductModel if found, otherwise None.
        """
        return self.session.get(ProductModel, product_id)

    def get_all(self) -> Sequence[ProductModel]:
        """Return all products in the database.

        Returns:
            A sequence of all ProductModel instances.
        """
        return list(self.session.scalars(sa.select(ProductModel)).all())

    def create(self, name: str, price: float, stock: int = 0) -> ProductModel:
        """Insert a new product and return it with the assigned UUID.

        Args:
            name: Product name.
            price: Product price.
            stock: Initial stock quantity (defaults to 0).

        Returns:
            The newly created ProductModel (flushed to the session so
            the UUID is populated).
        """
        import uuid

        new_product = ProductModel(id=uuid.uuid4(), name=name, price=price, stock=stock)
        self.session.add(new_product)
        self.session.flush()
        return new_product