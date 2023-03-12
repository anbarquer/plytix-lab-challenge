# -*- coding: utf-8 -*-

from uuid import uuid4

from bson.objectid import ObjectId
from pydantic import UUID4, Field, BaseModel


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
    owner: UUID4 = Field(default_factory=uuid4)
    sku: UUID4 = Field(default_factory=uuid4)
    title: str
    description: str
    weight: float
    price: float
    custom: dict[str, str | int | bool | list | None] = None


class ProductList(BaseModel):
    __root__: list[ProductResponse]
