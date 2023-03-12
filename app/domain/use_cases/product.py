# -*- coding: utf-8 -*-

from pydantic import UUID4

from app.domain.entities.product import ProductList, ProductResponse
from app.domain.repositories.family import FamilyRepo
from app.domain.repositories.product import ProductRepo


class ProductUseCase(object):
    product: ProductRepo
    family: FamilyRepo

    def __init__(
            self,
            product: ProductRepo,
            family: FamilyRepo,
    ) -> None:
        self.product = product
        self.family = family

    async def get_all(
            self,
            owner: UUID4,
    ) -> ProductList | None:
        return await self.product.get_all(owner=owner)

    async def create_product(
            self,
            owner: UUID4,
            title: str,
            description: str,
            weight: float,
            price: float,
            custom: dict[str, str | int | bool | list | None] = None,
    ) -> None:
        await self.product.create(
            owner=owner,
            title=title,
            description=description,
            weight=weight,
            price=price,
            custom=custom,
        )

    async def get_by_id(
            self,
            owner: UUID4,
            product_id: int,
    ) -> ProductResponse | None:
        return await self.product.get_by_id(
            owner=owner,
            product_id=product_id,
        )
