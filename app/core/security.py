# -*- coding: utf-8 -*-

from fastapi import status, Header
from httpx import Response, AsyncClient

from app.core.config import settings
from app.core.exceptions import WarningException, ErrorException
from app.core.extensions import logger
from app.infra.proxy.repositories.auth import AuthRepo

CHALLENGE_BEARER_TOKENS: dict = {
    'plytixlabchallenge1': '24db5072-3a6a-4aa5-b45c-ec6606b49dee',
    'plytixlabchallenge2': 'ba50895f-2a40-4b88-bb6e-8859914742b5',
}


async def verify_token(
        authorization: str = Header()
) -> None:
    try:
        _, token = authorization.split(' ')

        if settings.USER_MANAGEMENT:
            logger.debug('User management flag active. Checking for bearer tokens')
            async with AsyncClient():
                response: Response = await AuthRepo().decode_token(token=token)

                if response.status_code != status.HTTP_200_OK:
                    raise ErrorException(
                        status_code=response.status_code,
                        detail=[
                            {
                                'loc': [
                                    'external'
                                ],
                                'msg': f'verify: {authorization}, '
                                       f'url: {response.url}, '
                                       f'status: {response.status_code}',
                                'type': 'external_service_error'
                            }
                        ]
                    )

                try:
                    decoded: dict = response.json()
                    if not decoded.get('active'):
                        raise WarningException(
                            status_code=status.HTTP_403_FORBIDDEN,
                            detail=[
                                {
                                    'loc': [
                                        'external'
                                    ],
                                    'msg': 'Unauthorized token',
                                    'type': 'external_service_error'
                                }
                            ]
                        )

                    return decoded.get('uuid')

                except AttributeError:
                    raise WarningException(
                        status_code=status.HTTP_403_FORBIDDEN,
                        detail=[
                            {
                                'loc': [
                                    'external'
                                ],
                                'msg': 'Unauthorized token',
                                'type': 'external_service_error'
                            }
                        ]
                    )

        if token not in CHALLENGE_BEARER_TOKENS.keys():
            raise WarningException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail=[
                    {
                        'loc': [
                            'external'
                        ],
                        'msg': 'Unauthorized token',
                        'type': 'external_service_error'
                    }
                ]
            )

        logger.debug('User management flag inactive. Mocking token')
        return CHALLENGE_BEARER_TOKENS.get(token)

    except ValueError:
        raise WarningException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail=[
                {
                    'loc': [
                        'external'
                    ],
                    'msg': 'Unauthorized token',
                    'type': 'external_service_error'
                }
            ]
        )
