# -*- coding: utf-8 -*-

from fastapi import status, Header
from httpx import Response, AsyncClient

from app.core.exceptions import WarningException
from app.infra.proxy.repositories.auth import AuthRepo

LAB_CHALLENGE_TOKENS: dict = {
    'plytixlabchallenge1': {
        'uuid': '24db5072-3a6a-4aa5-b45c-ec6606b49dee',
        'active': True
    },
    'plytixlabchallenge2': {
        'uuid': 'ba50895f-2a40-4b88-bb6e-8859914742b5',
        'active': True,
    },
    'plytixlabchallenge3': {
        'uuid': 'd1a6fe9a-52fa-4b2c-9746-5aec51c73c3e',
        'active': False,
    }
}


def mock_verfy_token(
        authorization: str = Header()
) -> None:
    try:
        _, token = authorization.split(' ')

        if token not in LAB_CHALLENGE_TOKENS.keys() or not LAB_CHALLENGE_TOKENS.get(token).get('active'):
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

        return LAB_CHALLENGE_TOKENS.get(token).get('uuid')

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


async def verify_token(
        authorization: str = Header()
) -> None:
    _, token = authorization.split(' ')

    async with AsyncClient():
        response: Response = await AuthRepo().decode_token(token=token)

        if response.status_code != status.HTTP_200_OK:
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
