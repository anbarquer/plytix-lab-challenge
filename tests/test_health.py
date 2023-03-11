# -*- coding: utf-8 -*-

import pytest
from fastapi import status
from httpx import AsyncClient

from app.main import app


@pytest.mark.asyncio
async def test_health():
    async with AsyncClient(app=app, base_url='http://test') as test_client:
        response = await test_client.get(url='/health-check/')
    assert response.status_code == status.HTTP_200_OK
