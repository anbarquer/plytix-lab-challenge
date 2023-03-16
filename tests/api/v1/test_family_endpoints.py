# -*- coding: utf-8 -*-

from functools import partial
from unittest import mock

import pytest
from fastapi import status
from httpx import AsyncClient

from app.core.config import settings
from app.infra.database.mongodb import object_id_from_int
from app.main import app


@pytest.mark.asyncio
async def test_get_all():
    with mock.patch('app.api.v1.endpoints.family.FamilyMongoDBRepo') as mock_family_repo:
        mock_family_repo.return_value.get_all = mock.AsyncMock()
        mock_family_repo.return_value.get_all.return_value = [
            {
                '_id': 1,
                'owner': '24db5072-3a6a-4aa5-b45c-ec6606b49dee',
                'name': 'Books',
                'parent': None,
                'attributes': {
                    'author': 'str',
                    'isbn': 'str',
                    'publisher': 'str',
                    'pages': 'int'
                }
            }
        ]

        async with AsyncClient(app=app, base_url=f'http://{settings.PROJECT_NAME}') as test_client:
            response = await test_client.get(
                headers={
                    'Authorization': 'Bearer plytixlabchallenge1'
                },
                url='/api/v1/family/',
            )

    assert response.status_code == status.HTTP_200_OK
    assert mock_family_repo.call_count == 1
    assert mock_family_repo.return_value.get_all.await_count == 1
    assert response.json() == [
        {
            '_id': 1,
            'owner': '24db5072-3a6a-4aa5-b45c-ec6606b49dee',
            'name': 'Books',
            'parent': None,
            'attributes': {
                'author': 'str',
                'isbn': 'str',
                'publisher': 'str',
                'pages': 'int'
            }
        }
    ]


@pytest.mark.asyncio
async def test_get_by_id():
    with mock.patch('app.api.v1.endpoints.family.FamilyMongoDBRepo') as mock_family_repo:
        mock_family_repo.return_value.get_by_id = mock.AsyncMock()
        mock_family_repo.return_value.get_by_id.return_value = {
            '_id': object_id_from_int(1),
            'owner': '24db5072-3a6a-4aa5-b45c-ec6606b49dee',
            'name': 'Books',
            'parent': None,
            'attributes': {
                'author': 'str',
                'isbn': 'str',
                'publisher': 'str',
                'pages': 'int'
            }
        }
        async with AsyncClient(app=app, base_url=f'http://{settings.PROJECT_NAME}') as test_client:
            response = await test_client.get(
                headers={
                    'Authorization': 'Bearer plytixlabchallenge1'
                },
                url='/api/v1/family/1/',
            )

    assert response.status_code == status.HTTP_200_OK
    assert mock_family_repo.call_count == 1
    assert mock_family_repo.return_value.get_by_id.await_count == 1
    assert response.json() == {
        '_id': 1,
        'owner': '24db5072-3a6a-4aa5-b45c-ec6606b49dee',
        'name': 'Books',
        'parent': None,
        'attributes': {
            'author': 'str',
            'isbn': 'str',
            'publisher': 'str',
            'pages': 'int'
        }
    }


@pytest.mark.asyncio
async def test_inactive_token_error():
    async with AsyncClient(app=app, base_url=f'http://{settings.PROJECT_NAME}') as test_client:
        response = await test_client.get(
            headers={
                'Authorization': 'Bearer plytixlabchallenge3'
            },
            url='/api/v1/family/',
        )

    assert response.status_code == status.HTTP_403_FORBIDDEN
    assert response.json() == {
        'detail': [
            {
                'loc': [
                    'external'
                ],
                'msg': 'Unauthorized token',
                'type': 'external_service_error'
            }
        ]
    }


@pytest.mark.asyncio
async def test_wrong_header_format_error():
    async with AsyncClient(app=app, base_url=f'http://{settings.PROJECT_NAME}') as test_client:
        response = await test_client.get(
            headers={
                'Authorization': ''
            },
            url='/api/v1/family/',
        )

    assert response.status_code == status.HTTP_403_FORBIDDEN
    assert response.json() == {
        'detail': [
            {
                'loc': [
                    'external'
                ],
                'msg': 'Unauthorized token',
                'type': 'external_service_error'
            }
        ]
    }


@pytest.mark.asyncio
async def test_missing_header_error():
    async with AsyncClient(app=app, base_url=f'http://{settings.PROJECT_NAME}') as test_client:
        response = await test_client.get(
            url='/api/v1/family/',
        )

    assert response.status_code == status.HTTP_422_UNPROCESSABLE_ENTITY
    assert response.json() == {
        'detail': [
            {
                'loc': [
                    'header',
                    'authorization'
                ],
                'msg': 'field required',
                'type': 'value_error.missing'
            }
        ]
    }


@pytest.mark.asyncio
async def test_method_not_allowed():
    async with AsyncClient(app=app, base_url=f'http://{settings.PROJECT_NAME}') as test_client:
        for req in (
                partial(test_client.put),
                partial(test_client.delete),
                partial(test_client.patch),
                partial(test_client.options),
        ):
            response = await req(
                headers={
                    'Authorization': 'Bearer plytixlabchallenge1'
                },
                url='/api/v1/family/',
            )
            assert response.status_code == status.HTTP_405_METHOD_NOT_ALLOWED
