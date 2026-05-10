# main.py
from fastapi import FastAPI
from .routes import product

app = FastAPI(title="Seafood Processor API")

app.include_router(product.router)

# Simple health check
@app.get("/health")
async def health_check():
    return {"status": "ok"}
