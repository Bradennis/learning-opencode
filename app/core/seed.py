"""Seed the database with sample data on first run."""

import uuid

from sqlalchemy import func, select
from sqlalchemy.orm import Session

from app.core.db import Base, engine
from app.products.models import ProductModel


def seed_db() -> None:
    Base.metadata.create_all(engine)

    session = Session(engine)
    count = session.execute(select(func.count()).select_from(ProductModel)).scalar_one()
    if count == 0:
        dummy = [
            ProductModel(id=uuid.uuid4(), name="Wireless Mouse", price=29.99, stock=150),
            ProductModel(id=uuid.uuid4(), name="Mechanical Keyboard", price=89.50, stock=75),
            ProductModel(id=uuid.uuid4(), name="USB-C Hub", price=45.00, stock=200),
            ProductModel(id=uuid.uuid4(), name="Monitor Stand", price=34.99, stock=120),
            ProductModel(id=uuid.uuid4(), name="Laptop Sleeve", price=19.99, stock=300),
        ]
        session.add_all(dummy)
        session.commit()
    session.close()