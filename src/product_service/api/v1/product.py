from product_service import *
from product_service.core.constants import API_V1
from fastapi import APIRouter, HTTPException, Depends, status

router = APIRouter(prefix=API_V1)


@router.get("/product")
async def get_all_products():
    ...


@router.get("/product/{product_id}")
async def get_a_product(product_id: int):
    ...


@router.get("/product/search_by_sku/{sku}")
async def get_a_product_by_sku(sku: str):
    ...


@router.get("/product/search_by_text/{text}")
async def search_products_by_text(text: str):
    ...


@router.get("/product/search_by_family/{product_family_name}")
async def search_products_by_family(product_family_name: str):
    ...


@router.post("/product", status_code=status.HTTP_201_CREATED)
async def create_product(product: ProductDTO):
    ...


@router.put("/product/{product_id}")
async def update_product(product_id: int, product: ProductDTO):
    ...


@router.delete("/product/{product_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_product(product_id: int):
    ...


@router.post("/product/bulk_load")
async def bulk_create_product(url: str):
    ...
