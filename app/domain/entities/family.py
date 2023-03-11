# -*- coding: utf-8 -*-

from pydantic import BaseModel


class Family(BaseModel):
    name: str
    parent: str | None = None
    attributes: dict[str, str | int | bool | list | None] = None
