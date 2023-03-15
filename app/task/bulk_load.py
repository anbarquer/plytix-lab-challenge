# -*- coding: utf-8 -*-

import json
import re
import tempfile

import httpx
from fastapi import status
from pydantic import HttpUrl

from app.core.exceptions import WarningException
from app.core.extensions import logger
from app.domain.repositories.family import FamilyRepo
from app.domain.repositories.product import ProductRepo


# https://stackoverflow.com/questions/7160737/how-to-validate-a-url-in-python-malformed-or-not
def valid_url(url: str) -> str:
    regex = re.compile(
        r'^(?:http|ftp)s?://'  # http:// or https://
        r'(?:(?:[A-Z0-9](?:[A-Z0-9-]{0,61}[A-Z0-9])?\.)+(?:[A-Z]{2,6}\.?|[A-Z0-9-]{2,}\.?)|'  # domain...
        r'localhost|'  # localhost...
        r'\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3})'  # ...or ip
        r'(?::\d+)?'  # optional port
        r'(?:/?|[/?]\S+)$', re.IGNORECASE)

    if bool(re.match(regex, url)) is not True:
        raise WarningException(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            detail=[
                {
                    'loc': [
                        'path',
                        'url'
                    ],
                    'msg': 'Malformed URL',
                    'type': 'value_error.validation'
                }
            ]
        )

    return url


async def bulk_load_products_from_url(
        url: HttpUrl,
        repo: ProductRepo | FamilyRepo,
) -> None:
    try:
        logger.debug('bulk loading products from %s' % url)
        r = httpx.get(url=url)

        if r.status_code != status.HTTP_200_OK:
            logger.error('bulk loading products from %s failed. status_code: %s' % (url, r.status_code))
            return

        with tempfile.NamedTemporaryFile() as tmp:
            tmp.write(r.content)

            with open(tmp.name) as input_stream:
                for line in input_stream:
                    data: dict = json.loads(line)
                    await repo.create(**data)

        logger.debug('bulk loading products from %s OK' % url)

    except Exception as err:
        logger.error('bulk loading products from %s failed. reason %s' % (url, str(err)))
