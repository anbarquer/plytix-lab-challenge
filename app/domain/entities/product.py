# -*- coding: utf-8 -*-

from uuid import uuid4

from bson.objectid import ObjectId
from pydantic import BaseModel, Field as PydanticField
from pydantic import UUID4, Field

from app.domain.entities import PyObjectId
from app.infra.database.mongodb import int_from_object_id


class ProductRequest(BaseModel):
    title: str
    description: str
    weight: float
    price: float
    custom: dict[str, str | int | bool | list | None] = None

    class Config:
        allow_population_by_field_name = True
        arbitrary_types_allowed = True
        schema_extra: dict = {
            'examples': [
                {
                    'title': 'regional',
                    'description': 'streamline viral metrics',
                    'price': 33,
                    'weight': 90,
                    'custom': None
                },
                {
                    'title': 'infrastructure',
                    'description': 'integrate B2C eyeballs',
                    'price': 94,
                    'weight': 94,
                    'custom': None
                },
                {
                    'title': 'algorithm',
                    'description': 'repurpose viral convergence',
                    'price': 80,
                    'weight': 31,
                    'custom': None
                }
            ]
        }


class ProductResponse(BaseModel):
    id: PyObjectId = PydanticField(default_factory=PyObjectId, alias='_id')
    owner: UUID4 = Field(default_factory=uuid4)
    sku: UUID4 = Field(default_factory=uuid4)
    title: str
    description: str
    weight: float
    price: float
    custom: dict[str, str | int | bool | list | None] = None

    class Config:
        allow_population_by_field_name = True
        arbitrary_types_allowed = True
        json_encoders = {
            ObjectId: lambda v: int_from_object_id(v),
        }
        schema_extra: dict = {
            'examples': [
                {
                    '_id': 8,
                    'owner': 'ba50895f-2a40-4b88-bb6e-8859914742b5',
                    'sku': '9958750e-a419-4b75-8395-5b6e33fff5f0',
                    'title': 'regional',
                    'description': 'streamline viral metrics',
                    'price': 33,
                    'weight': 90,
                    'custom': None
                },
                {
                    '_id': 11,
                    'owner': 'ba50895f-2a40-4b88-bb6e-8859914742b5',
                    'sku': 'b01b1f11-e00e-4d8e-b2ba-136d4495e66c',
                    'title': 'infrastructure',
                    'description': 'integrate B2C eyeballs',
                    'price': 94,
                    'weight': 94,
                    'custom': None
                },
                {
                    '_id': 13,
                    'owner': 'ba50895f-2a40-4b88-bb6e-8859914742b5',
                    'sku': '4e3d9f56-73b1-48fc-b981-f4ddfa6bdf40',
                    'title': 'algorithm',
                    'description': 'repurpose viral convergence',
                    'price': 80,
                    'weight': 31,
                    'custom': None
                }
            ]
        }


class ProductList(BaseModel):
    __root__: list[ProductResponse]
