# -*- coding: utf-8 -*-


from fastapi import Header, status
from httpx import Response, AsyncClient

from app.core.exceptions import WarningException, ErrorException
from app.infra.proxy.repositories.auth import AuthRepo


async def verify_token(
        authorization: str = Header(),
) -> None:
    _, token = authorization.split(' ')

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


"""
            json = lambda: [{
                'id': '4aeasdfa-ff23-4c3b-a8d3-a485451445266',
                'createdTimestamp': 1663073200170,
                'username': 'test@test.com',
                'enabled': True,
                'totp': False,
                'emailVerified': False,
                'firstName': 'Test',
                'lastName': 'Case',
                'email': 'test@test.com',
                'attributes': {
                    'accept_privacy_policy': [
                        'True'
                    ]
                },
                'disableableCredentialTypes': [],
                'requiredActions': [],
                'notBefore': 0,
                'access': {
                    'manageGroupMembership': True,
                    'view': True,
                    'mapRoles': True,
                    'impersonate': False,
                    'manage': True
                }
            }],
"""
