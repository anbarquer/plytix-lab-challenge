# -*- coding: utf-8 -*-

import uuid

from pydantic import UUID4

from app.core.extensions import logger
from app.domain.repositories.product import ProductRepo
from app.infra.database.mongodb import object_id_from_int, IDX_PRODUCT, mongo_db, int_from_object_id


class ProductMongoDBRepo(ProductRepo):
    async def get_by_id(
            self,
            product_id: int,
            owner: str,
    ) -> dict | None:
        logger.debug('get product %s. owner %s' % (product_id, owner))
        with mongo_db() as mongo:
            return mongo.product.find_one({
                '_id': object_id_from_int(product_id),
                'owner': owner,
            })

    async def get_all(
            self,
            owner: str,
    ) -> list:
        logger.debug('get all products. owner %s' % owner)
        # TODO: Check how to use pydantic to deserialize ObjectId for lists
        # https://stackoverflow.com/questions/55762673/how-to-parse-list-of-models-with-pydantic
        # rows = ProductList.parse_obj(
        #     [ProductResponse(**row) for row in list(mongo.product.find({'owner': {'$eq': owner}}))]
        # )
        rows: list = []
        with mongo_db() as mongo:
            for row in list(mongo.product.find({'owner': {'$eq': owner}})):
                rows.append({
                    '_id': int_from_object_id(row['_id']),
                    'owner': row['owner'],
                    'sku': row['sku'],
                    'title': row['title'],
                    'description': row['description'],
                    'price': row['price'],
                    'weight': row['weight'],
                    'custom': row['custom'],
                })

        return rows

    async def create(
            self,
            owner: UUID4,
            title: str,
            description: str,
            weight: float,
            price: float,
            custom: dict[str, str | int | bool | list | None] = None
    ) -> None:
        logger.debug('create product %s. owner %s' % (title, owner))
        with mongo_db() as mongo:
            return mongo.product.insert_one({
                '_id': object_id_from_int(next(IDX_PRODUCT)),
                'owner': owner,
                'sku': str(uuid.uuid4()),
                'title': title,
                'description': description,
                'weight': weight,
                'price': price,
                'custom': custom
            })

    async def update(
            self,
            product_id: int,
            owner: UUID4,
            title: str,
            description: str,
            weight: float,
            price: float,
            extra: dict[str, str | int | bool | list | None] = None
    ) -> None:
        logger.debug('update product %s. owner %s' % (product_id, owner))
        with mongo_db() as mongo:
            return mongo.product.update_one({
                '_id': object_id_from_int(product_id),
                '$set': {
                    'owner': owner,
                    'title': title,
                    'description': description,
                    'weight': weight,
                    'price': price,
                    'extra': extra
                }
            })

    async def delete(
            self,
            product_id: int,
            owner: UUID4,
    ) -> None:
        logger.debug('delete product %s for %s' % (product_id, owner))
        with mongo_db() as mongo:
            return mongo.product.delete_one({
                '_id': object_id_from_int(product_id),
                'owner': owner,
            })
