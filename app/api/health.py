# -*- coding: utf-8 -*-

from fastapi import APIRouter, status
from fastapi.responses import Response

router = APIRouter()


@router.get(path='/')
async def health_check() -> Response:
    return Response(status_code=status.HTTP_200_OK)
