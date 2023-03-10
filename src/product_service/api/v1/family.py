from product_service import *
from product_service.core.constants import API_V1
from fastapi import APIRouter, HTTPException, Depends, status

router = APIRouter(prefix=API_V1)


@router.get("/family")
async def get_all_families():
    ...


@router.get("/family/{family_id}")
async def get_a_family(family_id: int):
    ...


@router.post("/family", status_code=status.HTTP_201_CREATED)
async def create_family(family: ProductFamilyDTO):
    ...


@router.put("/family/{family_id}")
async def update_family(family_id: int, family: ProductFamilyDTO):
    ...


@router.delete("/family/{family_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_family(family_id: int):
    ...
