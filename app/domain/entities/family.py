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


class FamilyList(BaseModel):
    __root__: list[FamilyResponse]
