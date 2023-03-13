# -*- coding: utf-8 -*-

from pydantic import UUID4

from app.core.extensions import logger
from app.domain.repositories.family import FamilyRepo
from app.infra.database.mongodb import object_id_from_int, IDX_FAMILY, mongo_db, int_from_object_id


class FamilyMongoDBRepo(FamilyRepo):
    async def get_by_id(
            self,
            family_id: int,
            owner: str,
    ) -> dict | None:
        logger.debug('get family %s. owner %s' % (family_id, owner))
        with mongo_db() as mongo:
            return mongo.family.find_one({
                '_id': object_id_from_int(family_id),
                'owner': owner,
            })

    async def get_all(
            self,
            owner: str,
    ) -> list:
        logger.debug('get all families. owner %s' % owner)
        # TODO: Check how to use pydantic to deserialize ObjectId for lists
        # https://stackoverflow.com/questions/55762673/how-to-parse-list-of-models-with-pydantic
        # rows = FamilyList.parse_obj(
        #     [FamilyResponse(**row) for row in list(mongo.family.find({'owner': {'$eq': owner}})]
        # )
        rows: list = []
        with mongo_db() as mongo:
            for row in list(mongo.family.find({'owner': {'$eq': owner}})):
                rows.append({
                    '_id': int_from_object_id(row['_id']),
                    'owner': row['owner'],
                    'name': row['name'],
                    'parent': int_from_object_id(row['parent']) if row['parent'] is not None else None,
                    'attributes': row['attributes'],
                })

        return rows

    async def create(
            self,
            owner: UUID4,
            name: str,
            attributes: dict[str, str | int | bool | list | None],
            parent: str | None = None,
    ) -> None:
        logger.debug('create family %s. owner %s' % (name, owner))
        with mongo_db() as mongo:
            return mongo.family.insert_one({
                '_id': object_id_from_int(next(IDX_FAMILY)),
                'owner': owner,
                'name': name,
                'parent': parent,
                'attributes': attributes
            })

    async def update(
            self,
            family_id: int,
            owner: UUID4,
            name: str,
            attributes: dict[str, str | int | bool | list | None],
            parent: str | None = None
    ) -> None:
        logger.debug('update family %s. owner %s' % (family_id, owner))
        with mongo_db() as mongo:
            return mongo.family.update_one({
                '_id': object_id_from_int(family_id),
                'owner': owner
            },
                {'$set': {
                    'owner': owner,
                    'name': name,
                    'parent': parent,
                    'attributes': attributes
                }}, upsert=True)

    async def delete(
            self,
            family_id: int,
            owner: UUID4,
    ) -> None:
        logger.debug('delete family %s for %s' % (family_id, owner))
        with mongo_db() as mongo:
            return mongo.family.delete_one({
                '_id': object_id_from_int(family_id),
                'owner': owner,
            })
