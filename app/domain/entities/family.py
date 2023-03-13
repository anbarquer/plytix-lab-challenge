# -*- coding: utf-8 -*-

from uuid import uuid4

from bson.objectid import ObjectId
from pydantic import BaseModel, Field as PydanticField
from pydantic import UUID4, Field

from app.domain.entities import PyObjectId
from app.infra.database.mongodb import int_from_object_id


class FamilyRequest(BaseModel):
    name: str
    parent: str | None = None
    attributes: dict[str, str | int | bool | list | None] = None

    class Config:
        allow_population_by_field_name = True
        arbitrary_types_allowed = True
        json_encoders = {
            ObjectId: lambda v: int_from_object_id(v),
        }
        schema_extra: dict = {
            'examples': [
                {
                    'name': 'Books',
                    'parent': None,
                    'attributes': {
                        'author': 'str',
                        'isbn': 'str',
                        'publisher': 'str',
                        'pages': 'int'
                    }
                },
                {
                    'name': 'Comics',
                    'parent': 1,
                    'attributes': {
                        'artists': 'array',
                        'format': 'str'
                    }
                }
            ]
        }


class FamilyResponse(BaseModel):
    id: PyObjectId = PydanticField(default_factory=PyObjectId, alias='_id')
    owner: UUID4 = Field(default_factory=uuid4)
    name: str
    parent: str | None = None
    attributes: dict[str, str | int | bool | list | None] = None

    class Config:
        allow_population_by_field_name = True
        arbitrary_types_allowed = True
        json_encoders = {
            ObjectId: lambda v: int_from_object_id(v),
        }
        schema_extra: dict = {
            'examples': [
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
                },
                {
                    '_id': 3,
                    'owner': '24db5072-3a6a-4aa5-b45c-ec6606b49dee',
                    'name': 'Comics',
                    'parent': 1,
                    'attributes': {
                        'artists': 'array',
                        'format': 'str'
                    }
                }
            ]
        }


class FamilyList(BaseModel):
    __root__: list[FamilyResponse]
