# -*- coding: utf-8 -*-

import base64

from httpx import AsyncClient, Response

from app.core.config import settings
from app.domain.repositories.auth import AuthRepo


class AuthProxyRepo(AuthRepo):

    async def decode_token(
            self,
            token: str,
    ) -> Response:
        async with AsyncClient() as client:
            key: bytes = f'{settings.IDP_CLIENT_ID}:{settings.IDP_CLIENT_SECRET}'.encode('ascii')
            auth_token: str = base64.b64encode(key).decode()

            return await client.post(
                url=f'{settings.IDP_BASE_URL}{settings.IDP_INTROSPECT_ENDPOINT}'.format(
                    realm=settings.IDP_REALM_NAME,
                ),
                headers={
                    'Content-Type': 'application/x-www-form-urlencoded',
                    'Authorization': f'Basic {auth_token}'
                },
                data={
                    'token': token
                }
            )
