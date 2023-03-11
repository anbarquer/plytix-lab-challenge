# -*- coding: utf-8 -*-


from fastapi import APIRouter, status

from app.domain.entities.family import Family

router = APIRouter()


@router.get('/')
async def get_all_families():
    ...


@router.get('/family/{family_id}')
async def get_a_family(family_id: int):
    ...


@router.post('/', status_code=status.HTTP_201_CREATED)
async def create_family(family: Family):
    ...


@router.put('/{family_id}')
async def update_family(family_id: int, family: Family):
    ...


@router.delete('/{family_id}', status_code=status.HTTP_204_NO_CONTENT)
async def delete_family(family_id: int):
    ...
