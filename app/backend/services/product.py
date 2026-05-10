# services/product.py
from datetime import date
from typing import List
from sqlalchemy.orm import Session
from ..database.engine import Base, engine
from ..models.product import ProductCreate, Product
from ..database.engine import SessionLocal

# Simple in-memory inventory for demo
inventory = {
    "salmon": 100.0,
    "tuna": 80.0,
    "shrimp": 120.0,
}

# Dummy quality check function

def perform_quality_check(product: ProductCreate) -> List[dict]:
    # In real scenario, call external sensor or lab API
    return [
        {
            "check_id": 1,
            "date": date.today(),
            "result": "PASS",
            "notes": "Temperature within safe range"
        }
    ]

# Core logic: produce product

def produce_product(db: Session, product_in: ProductCreate) -> Product:
    # 1. Consume ingredients
    for ing in product_in.ingredients:
        if ing.name not in inventory:
            raise ValueError(f"Ingredient {ing.name} not found in inventory")
        if inventory[ing.name] < ing.quantity:
            raise ValueError(f"Insufficient {ing.name} stock")
        inventory[ing.name] -= ing.quantity

    # 2. Perform quality checks
    qc_results = perform_quality_check(product_in)

    # 3. Create product record
    product = Product(
        id=0,  # will be set by DB
        name=product_in.name,
        production_date=product_in.production_date,
        ingredients=product_in.ingredients,
        quality_checks=qc_results,
    )
    # In real DB, you would add to session and commit
    # For demo, just return
    return product

# Example usage
if __name__ == "__main__":
    sample = ProductCreate(
        name="Grilled Salmon",
        production_date=date.today(),
        ingredients=[
            {"name": "salmon", "quantity": 2.0},
            {"name": "shrimp", "quantity": 1.0},
        ],
    )
    prod = produce_product(SessionLocal(), sample)
    print(prod)
