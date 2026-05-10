# routes/product.py
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from ..database.engine import get_db
from ..models.product import ProductCreate, Product
from ..services.product import produce_product

router = APIRouter(prefix="/products", tags=["products"])

@router.post("/", response_model=Product)
async def create_product(product_in: ProductCreate, db: Session = Depends(get_db)):
    try:
        product = produce_product(db, product_in)
        return product
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

# For demo, a simple GET to list inventory
@router.get("/inventory", response_model=dict)
async def get_inventory(db: Session = Depends(get_db)):
    return inventory
