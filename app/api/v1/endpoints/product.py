# -*- coding: utf-8 -*-

from fastapi import APIRouter, status, Depends, Body

from app.core.security import verify_token
from app.domain.entities.product import ProductRequest, ProductList, ProductResponse
from app.domain.use_cases.product import ProductUseCase
from app.infra.database.repositories.family import FamilyMongoDBRepo
from app.infra.database.repositories.product import ProductMongoDBRepo

router = APIRouter()


@router.get(
    path='/'
)
async def get_all_products(
        owner=Depends(verify_token),
        use_case=Depends(
            lambda: ProductUseCase(
                family=FamilyMongoDBRepo(),
                product=ProductMongoDBRepo(),
            )
        )
) -> ProductList:
    return await use_case.get_all(
        owner=owner,
    )


@router.get(
    path='/{product_id}/',
    response_model=ProductResponse | None,
)
async def get_a_product(
        product_id: int,
        owner=Depends(verify_token),
        use_case=Depends(
            lambda: ProductUseCase(
                family=FamilyMongoDBRepo(),
                product=ProductMongoDBRepo(),
            )
        ),
) -> ProductResponse | None:
    return await use_case.get_by_id(
        product_id=product_id,
        owner=owner,
    )


@router.get("/product/search_by_sku/{sku}")
async def get_a_product_by_sku(sku: str):
    ...


@router.get("/product/search_by_text/{text}")
async def search_products_by_text(text: str):
    ...


@router.get("/product/search_by_family/{product_family_name}")
async def search_products_by_family(product_family_name: str):
    ...


@router.post(
    path='/',
    status_code=status.HTTP_201_CREATED
)
async def create_product(
        owner=Depends(verify_token),
        use_case=Depends(
            lambda: ProductUseCase(
                family=FamilyMongoDBRepo(),
                product=ProductMongoDBRepo(),
            )
        ),
        product: ProductRequest = Body(...)
) -> None:
    return await use_case.create_product(
        owner=owner,
        title=product.title,
        description=product.description,
        weight=product.weight,
        price=product.price,
        custom=product.custom,
    )


@router.put("/product/{product_id}")
async def update_product(product_id: int, product: ProductRequest):
    ...


@router.delete("/product/{product_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_product(product_id: int):
    ...


@router.post("/product/bulk_load")
async def bulk_create_product(url: str):
    ...
