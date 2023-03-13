# -*- coding: utf-8 -*-

from contextlib import contextmanager
from itertools import count

import bson
from fastapi import status
from pymongo import MongoClient, TEXT
from app.core.config import settings
from app.core.exceptions import ErrorException

IDX_FAMILY = count(1)
IDX_PRODUCT = count(1)


def object_id_from_int(n):
    s = str(n)
    s = '0' * (24 - len(s)) + s
    return bson.ObjectId(s)


def int_from_object_id(obj):
    return int(str(obj))


@contextmanager
def mongo_db(
):
    client = MongoClient(host=settings.MONGODB_HOST, port=settings.MONGODB_PORT)
    database = client[f'{settings.MONGODB_DATABASE}']

    try:
        yield database
    except Exception as exc:
        raise ErrorException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=[
                {
                    'loc': [
                        'db',
                    ],
                    'msg': f'There was an error on database service: {str(exc)}',
                    'type': 'error',
                }
            ]
        )


async def init_idx():
    with mongo_db() as mongo:
        mongo.product.create_index([('sku', TEXT)], name='search_index_sku')
        mongo.product.create_index([('title', TEXT)], name='search_index_title')
        mongo.product.create_index([('description', TEXT)], name='search_index_description')