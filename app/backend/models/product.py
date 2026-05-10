# models/product.py
from datetime import date
from typing import List, Optional
from pydantic import BaseModel

class IngredientInfo(BaseModel):
    name: str
    quantity: float  # in kg

class QualityCheckResult(BaseModel):
    check_id: int
    date: date
    result: str
    notes: Optional[str] = None

class ProductBase(BaseModel):
    name: str
    production_date: date
    ingredients: List[IngredientInfo]
    quality_checks: List[QualityCheckResult] = []

class ProductCreate(ProductBase):
    pass

class Product(ProductBase):
    id: int

    class Config:
        orm_mode = True
