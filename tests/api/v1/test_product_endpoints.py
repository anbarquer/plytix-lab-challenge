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
    with mock.patch('app.api.v1.endpoints.product.ProductMongoDBRepo') as mock_product_repo:
        mock_product_repo.return_value.get_all = mock.AsyncMock()
        mock_product_repo.return_value.get_all.return_value = [
            {
                '_id': 3,
                'owner': '24db5072-3a6a-4aa5-b45c-ec6606b49dee',
                'sku': '43c1d795-a651-4eff-929b-d3bf04f91941',
                'title': 'Phased leading edge knowledge base',
                'description': 'ut suscipit a feugiat et eros vestibulum',
                'price': 80.4,
                'weight': 38.24,
                'custom': {
                    'author': 'Arel Carletto',
                    'isbn': '854936938-1',
                    'publisher': 'American woodcock',
                    'company': 'Crane, sarus',
                    'artists': [
                        'Elyssa Woller',
                        'Felecia Blazeby',
                        'Drona Issit'
                    ],
                    'genre': 'Comedy|Drama',
                    'date': '14-Dec-2019',
                    'platform': '59779-827'
                }
            }
        ]

        async with AsyncClient(app=app, base_url=f'http://{settings.PROJECT_NAME}') as test_client:
            response = await test_client.get(
                headers={
                    'Authorization': 'Bearer plytixlabchallenge1'
                },
                url='/api/v1/product/',
            )

    assert response.status_code == status.HTTP_200_OK
    assert mock_product_repo.call_count == 1
    assert mock_product_repo.return_value.get_all.await_count == 1
    assert response.json() == [
        {
            '_id': 3,
            'owner': '24db5072-3a6a-4aa5-b45c-ec6606b49dee',
            'sku': '43c1d795-a651-4eff-929b-d3bf04f91941',
            'title': 'Phased leading edge knowledge base',
            'description': 'ut suscipit a feugiat et eros vestibulum',
            'price': 80.4,
            'weight': 38.24,
            'custom': {
                'author': 'Arel Carletto',
                'isbn': '854936938-1',
                'publisher': 'American woodcock',
                'company': 'Crane, sarus',
                'artists': [
                    'Elyssa Woller',
                    'Felecia Blazeby',
                    'Drona Issit'
                ],
                'genre': 'Comedy|Drama',
                'date': '14-Dec-2019',
                'platform': '59779-827'
            }
        }
    ]


@pytest.mark.asyncio
async def test_get_by_id():
    with mock.patch('app.api.v1.endpoints.product.ProductMongoDBRepo') as mock_product_repo:
        mock_product_repo.return_value.get_by_id = mock.AsyncMock()
        mock_product_repo.return_value.get_by_id.return_value = {
            '_id': object_id_from_int(3),
            'owner': '24db5072-3a6a-4aa5-b45c-ec6606b49dee',
            'sku': '43c1d795-a651-4eff-929b-d3bf04f91941',
            'title': 'Phased leading edge knowledge base',
            'description': 'ut suscipit a feugiat et eros vestibulum',
            'price': 80.4,
            'weight': 38.24,
            'custom': {
                'author': 'Arel Carletto',
                'isbn': '854936938-1',
                'publisher': 'American woodcock',
                'company': 'Crane, sarus',
                'artists': [
                    'Elyssa Woller',
                    'Felecia Blazeby',
                    'Drona Issit'
                ],
                'genre': 'Comedy|Drama',
                'date': '14-Dec-2019',
                'platform': '59779-827'
            }
        }
        async with AsyncClient(app=app, base_url=f'http://{settings.PROJECT_NAME}') as test_client:
            response = await test_client.get(
                headers={
                    'Authorization': 'Bearer plytixlabchallenge1'
                },
                url='/api/v1/product/3/',
            )

    assert response.status_code == status.HTTP_200_OK
    assert mock_product_repo.call_count == 1
    assert mock_product_repo.return_value.get_by_id.await_count == 1
    assert response.json() == {
        '_id': 3,
        'owner': '24db5072-3a6a-4aa5-b45c-ec6606b49dee',
        'sku': '43c1d795-a651-4eff-929b-d3bf04f91941',
        'title': 'Phased leading edge knowledge base',
        'description': 'ut suscipit a feugiat et eros vestibulum',
        'price': 80.4,
        'weight': 38.24,
        'custom': {
            'author': 'Arel Carletto',
            'isbn': '854936938-1',
            'publisher': 'American woodcock',
            'company': 'Crane, sarus',
            'artists': [
                'Elyssa Woller',
                'Felecia Blazeby',
                'Drona Issit'
            ],
            'genre': 'Comedy|Drama',
            'date': '14-Dec-2019',
            'platform': '59779-827'
        }
    }


@pytest.mark.asyncio
async def test_inactive_token_error():
    async with AsyncClient(app=app, base_url=f'http://{settings.PROJECT_NAME}') as test_client:
        response = await test_client.get(
            headers={
                'Authorization': 'Bearer plytixlabchallenge3'
            },
            url='/api/v1/product/',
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
            url='/api/v1/product/',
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
            url='/api/v1/product/',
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
async def test_get_by_sku():
    with mock.patch('app.api.v1.endpoints.product.ProductMongoDBRepo') as mock_product_repo:
        mock_product_repo.return_value.get_by_sku = mock.AsyncMock()
        mock_product_repo.return_value.get_by_sku.return_value = {
            '_id': object_id_from_int(19),
            'owner': '24db5072-3a6a-4aa5-b45c-ec6606b49dee',
            'sku': 'f212c6a5-d68e-4fcb-a72e-da49270d4912',
            'title': 'Multi-layered systematic budgetary management',
            'description': 'id nulla ultrices aliquet maecenas',
            'weight': 37.74,
            'price': 19.0,
            'custom': {
                'author': 'Benji Earsman',
                'isbn': '236217849-8',
                'publisher': 'Kirk\'s dik dik',
                'pages': '56',
                'company': 'Screamer, crested',
                'pegi': '10',
                'artists': [
                    'Lonnard L\'oiseau',
                    'Gram Grcic',
                    'Mortimer Corhard'
                ],
                'genre': 'Comedy',
                'date': '25-Nov-2018',
                'platform': '50481-3300'
            }
        }

        async with AsyncClient(app=app, base_url=f'http://{settings.PROJECT_NAME}') as test_client:
            response = await test_client.get(
                headers={
                    'Authorization': 'Bearer plytixlabchallenge1'
                },
                url='/api/v1/product/search_by_sku/f212c6a5-d68e-4fcb-a72e-da49270d4912/',
            )

    assert response.status_code == status.HTTP_200_OK
    assert response.json() == {
        '_id': 19,
        'owner': '24db5072-3a6a-4aa5-b45c-ec6606b49dee',
        'sku': 'f212c6a5-d68e-4fcb-a72e-da49270d4912',
        'title': 'Multi-layered systematic budgetary management',
        'description': 'id nulla ultrices aliquet maecenas',
        'weight': 37.74,
        'price': 19.0,
        'custom': {
            'author': 'Benji Earsman',
            'isbn': '236217849-8',
            'publisher': "Kirk's dik dik",
            'pages': '56',
            'company': 'Screamer, crested',
            'pegi': '10',
            'artists': [
                "Lonnard L'oiseau",
                'Gram Grcic',
                'Mortimer Corhard'
            ],
            'genre': 'Comedy',
            'date': '25-Nov-2018',
            'platform': '50481-3300'
        }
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
                url='/api/v1/product/',
            )
            assert response.status_code == status.HTTP_405_METHOD_NOT_ALLOWED
