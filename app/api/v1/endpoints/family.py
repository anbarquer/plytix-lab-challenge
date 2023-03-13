# -*- coding: utf-8 -*-

from fastapi import APIRouter, status, Body, Depends

from app.core.config import settings
from app.core.security import verify_token, mock_verfy_token
from app.domain.entities.family import FamilyRequest, FamilyResponse
from app.domain.use_cases.family import FamilyUseCase
from app.infra.database.repositories.family import FamilyMongoDBRepo
from app.infra.database.repositories.product import ProductMongoDBRepo

router = APIRouter()


@router.get(
    path='/',
)
async def get_all_families(
        owner=Depends(verify_token if settings.USER_MANAGEMENT is True else mock_verfy_token),
        use_case=Depends(
            lambda: FamilyUseCase(
                family=FamilyMongoDBRepo(),
                product=ProductMongoDBRepo(),
            )
        )
) -> list[dict]:
    return await use_case.get_all(
        owner=owner,
    )


@router.get(
    path='/{family_id}/',
    response_model=FamilyResponse | None,
)
async def get_a_family(
        family_id: int,
        owner=Depends(verify_token if settings.USER_MANAGEMENT is True else mock_verfy_token),
        use_case=Depends(
            lambda: FamilyUseCase(
                family=FamilyMongoDBRepo(),
                product=ProductMongoDBRepo(),
            )
        ),
) -> FamilyResponse | None:
    return await use_case.get_by_id(
        owner=owner,
        family_id=family_id,
    )


@router.post(
    path='/',
    status_code=status.HTTP_201_CREATED
)
async def create_family(
        owner=Depends(verify_token if settings.USER_MANAGEMENT is True else mock_verfy_token),
        use_case=Depends(
            lambda: FamilyUseCase(
                family=FamilyMongoDBRepo(),
                product=ProductMongoDBRepo(),
            )
        ),
        family: FamilyRequest = Body(...)
):
    return await use_case.create_family(
        owner=owner,
        name=family.name,
        parent=family.parent,
        attributes=family.attributes,
    )


@router.put(
    path='/{family_id}/'
)
async def update_family(
        family_id: int,
        owner=Depends(verify_token if settings.USER_MANAGEMENT is True else mock_verfy_token),
        use_case=Depends(
            lambda: FamilyUseCase(
                family=FamilyMongoDBRepo(),
                product=ProductMongoDBRepo(),
            )
        ),
        family: FamilyRequest = Body(...)
) -> None:
    return await use_case.update_by_id(
        family_id=family_id,
        owner=owner,
        name=family.name,
        parent=family.parent,
        attributes=family.attributes,
    )


@router.delete(
    path='/{family_id}/',
    status_code=status.HTTP_204_NO_CONTENT,
)
async def delete_family(
        family_id: int,
        owner=Depends(verify_token if settings.USER_MANAGEMENT is True else mock_verfy_token),
        use_case=Depends(
            lambda: FamilyUseCase(
                family=FamilyMongoDBRepo(),
                product=ProductMongoDBRepo(),
            )
        ),
) -> None:
    return await use_case.delete_by_id(
        owner=owner,
        family_id=family_id,
    )
