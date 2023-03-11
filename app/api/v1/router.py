# -*- coding: utf-8 -*-

from fastapi import APIRouter

from app.api.v1.endpoints import family, product

v1_router = APIRouter()

v1_router.include_router(family.router, prefix='/family', tags=['family'])
v1_router.include_router(product.router, prefix='/product', tags=['product'])
