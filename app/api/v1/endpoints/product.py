# -*- coding: utf-8 -*-

from fastapi import APIRouter, status, Depends, Body, BackgroundTasks

from app.core.config import settings
from app.core.security import verify_token, mock_verfy_token
from app.domain.entities.product import ProductRequest, ProductResponse
from app.domain.use_cases.product import ProductUseCase
from app.infra.database.repositories.family import FamilyMongoDBRepo
from app.infra.database.repositories.product import ProductMongoDBRepo
from app.task.bulk_load import valid_url, bulk_load_products_from_url

router = APIRouter()


@router.get(
    path='/'
)
async def get_all_products(
        owner=Depends(verify_token if settings.USER_MANAGEMENT is True else mock_verfy_token),
        use_case=Depends(
            lambda: ProductUseCase(
                family=FamilyMongoDBRepo(),
                product=ProductMongoDBRepo(),
            )
        )
) -> list:
    return await use_case.get_all(
        owner=owner,
    )


@router.get(
    path='/{product_id}/',
    response_model=ProductResponse | None,
)
async def get_a_product(
        product_id: int,
        owner=Depends(verify_token if settings.USER_MANAGEMENT is True else mock_verfy_token),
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


@router.get(
    path='/search_by_sku/{sku}/'
)
async def get_a_product_by_sku(
        sku: str,
        owner=Depends(verify_token if settings.USER_MANAGEMENT is True else mock_verfy_token),
        use_case=Depends(
            lambda: ProductUseCase(
                family=FamilyMongoDBRepo(),
                product=ProductMongoDBRepo(),
            )
        ),
) -> ProductResponse | None:
    return await use_case.get_by_sku(
        sku=sku,
        owner=owner,
    )


@router.get(
    path='/search_by_text/{text}/'
)
async def search_products_by_text(
        text: str,
        owner=Depends(verify_token if settings.USER_MANAGEMENT is True else mock_verfy_token),
        use_case=Depends(
            lambda: ProductUseCase(
                family=FamilyMongoDBRepo(),
                product=ProductMongoDBRepo(),
            )
        ),
) -> list:
    return await use_case.get_by_text(
        text=text,
        owner=owner,
    )


@router.get(
    path='/search_by_family/{product_family_name}/'
)
async def search_products_by_family(
        product_family_name: str,
        owner=Depends(verify_token if settings.USER_MANAGEMENT is True else mock_verfy_token),
        use_case=Depends(
            lambda: ProductUseCase(
                family=FamilyMongoDBRepo(),
                product=ProductMongoDBRepo(),
            )
        ),
) -> list:
    return await use_case.search_products_by_family_name(
        owner=owner,
        product_family_name=product_family_name
    )


@router.post(
    path='/',
    status_code=status.HTTP_201_CREATED
)
async def create_product(
        owner=Depends(verify_token if settings.USER_MANAGEMENT is True else mock_verfy_token),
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


@router.put(
    path='/{product_id}/',
    status_code=status.HTTP_204_NO_CONTENT,
)
async def update_product(
        product_id: int,
        product: ProductRequest = Body(...),
        owner=Depends(verify_token if settings.USER_MANAGEMENT is True else mock_verfy_token),
        use_case=Depends(
            lambda: ProductUseCase(
                family=FamilyMongoDBRepo(),
                product=ProductMongoDBRepo(),
            )
        ),
) -> None:
    return await use_case.update_by_id(
        product_id=product_id,
        owner=owner,
        title=product.title,
        description=product.description,
        weight=product.weight,
        price=product.price,
        custom=product.custom,
    )


@router.delete(
    path='/{product_id}/',
    status_code=status.HTTP_204_NO_CONTENT
)
async def delete_product(
        product_id: int,
        owner=Depends(verify_token if settings.USER_MANAGEMENT is True else mock_verfy_token),
        use_case=Depends(
            lambda: ProductUseCase(
                family=FamilyMongoDBRepo(),
                product=ProductMongoDBRepo(),
            )
        ),
) -> None:
    return await use_case.delete_by_id(
        product_id=product_id,
        owner=owner
    )


@router.post(
    path='/bulk_load/',
    dependencies=[
        Depends(verify_token if settings.USER_MANAGEMENT is True else mock_verfy_token),
    ],
    status_code=status.HTTP_200_OK
)
async def bulk_create_product(
        background_tasks: BackgroundTasks,
        url: str = Depends(valid_url),
):
    background_tasks.add_task(
        bulk_load_products_from_url,
        url=url,
        repo=ProductMongoDBRepo()
    )
