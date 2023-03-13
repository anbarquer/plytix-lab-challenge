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
            'examples': []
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


class ProductList(BaseModel):
    __root__: list[ProductResponse]
