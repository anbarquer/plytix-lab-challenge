# -*- coding: utf-8 -*-

from pydantic import UUID4

from app.domain.entities.family import FamilyResponse
from app.domain.repositories.family import FamilyRepo
from app.domain.repositories.product import ProductRepo


class FamilyUseCase(object):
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
    ) -> list[dict]:
        return await self.family.get_all(owner=owner)

    async def create_family(
            self,
            owner: UUID4,
            name: str,
            parent: str | None = None,
            attributes: dict[str, str | int | bool | list | None] = None
    ) -> None:
        await self.family.create(
            owner=owner,
            name=name,
            parent=parent,
            attributes=attributes,
        )

    async def get_by_id(
            self,
            owner: UUID4,
            family_id: int,
    ) -> FamilyResponse | None:
        return await self.family.get_by_id(
            owner=owner,
            family_id=family_id,
        )

    async def delete_by_id(
            self,
            owner: UUID4,
            family_id: int,
    ) -> None:
        fam = await self.family.get_by_id(
            owner=owner,
            family_id=family_id,
        )

        deleted = await self.family.delete(
            owner=owner,
            family_id=family_id,
        )

        if deleted.deleted_count:
            affected: list = [f for f in await self.family.get_all(owner=owner) if f['parent'] == family_id]
            if affected:
                for family in affected:
                    await self.family.update(
                        owner=owner,
                        family_id=family['_id'],
                        name=family['name'],
                        attributes=family['attributes'],
                        parent=fam['parent'],
                    )

    async def update_by_id(
            self,
            owner: UUID4,
            family_id: int,
            name: str,
            attributes: dict[str, str | int | bool | list | None],
            parent: str | None = None
    ) -> None:
        await self.family.update(
            family_id=family_id,
            owner=owner,
            attributes=attributes,
            name=name,
            parent=parent,
        )
