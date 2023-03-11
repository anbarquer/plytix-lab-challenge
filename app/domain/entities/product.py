# -*- coding: utf-8 -*-

from typing import Any

from pydantic import BaseModel


class Product(BaseModel):
    owner: str
    sku: str
    title: str
    description: str
    weight: float
    price: float
    custom_attributes: dict[str, Any] | None = None
