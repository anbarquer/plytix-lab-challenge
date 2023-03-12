# -*- coding: utf-8 -*-

from uuid import uuid4

from bson.objectid import ObjectId
from pydantic import UUID4, Field, BaseModel

from app.domain.entities import PyObjectId


class FamilyRequest(BaseModel):
    name: str
    parent: str | None = None
    attributes: dict[str, str | int | bool | list | None] = None

    class Config:
        allow_population_by_field_name = True
        arbitrary_types_allowed = True
        schema_extra: dict = {
            'examples': []
        }


class FamilyResponse(BaseModel):
    owner: UUID4 = Field(default_factory=uuid4)
    name: str
    parent: str | None = None
    attributes: dict[str, str | int | bool | list | None] = None


class FamilyList(BaseModel):
    __root__: list[FamilyResponse]
