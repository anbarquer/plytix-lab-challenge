# -*- coding: utf-8 -*-

from pydantic import UUID4

from app.domain.entities.product import ProductResponse
from app.domain.repositories.family import FamilyRepo
from app.domain.repositories.product import ProductRepo
from app.infra.database.mongodb import int_from_object_id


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

    @staticmethod
    def _get_product_field_type(
            field: any
    ) -> str:
        _get_type_name = lambda x: type(x).__name__  # noqa

        match _get_type_name(field):
            case 'int':
                return 'int'
            case 'str':
                try:
                    int(field)
                    return 'int'
                except ValueError:
                    try:
                        float(field)
                        return 'float'
                    except ValueError:
                        return 'str'

            case 'NoneType':
                return 'null'
            case 'list':
                return 'array'
            case _:
                raise ValueError('type not supported' % (_get_type_name(field)))

    async def _has_family(
            self,
            owner: UUID4,
            product: dict,
            family: dict,
    ) -> bool:
        custom: dict = product['custom']
        attributes: dict = family['attributes']

        if custom is None:
            return False

        # product custom attrs contain all family attributes
        if all(attr in custom for attr in attributes):
            shared: list = list(
                (self._get_product_field_type(custom[k]), v) for (k, v) in attributes.items()
            )
            # product custom attrs types share family attribute type
            if all(a == b for a, b in shared):
                if family['parent'] is not None:
                    fam = await self.family.get_by_id(
                        owner=owner,
                        family_id=int_from_object_id(family['parent'])
                    )
                    return await self._has_family(owner=owner, product=product, family=fam)

                return True

        return False

    async def get_all(
            self,
            owner: UUID4,
    ) -> list[dict]:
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

    async def get_by_sku(
            self,
            owner: UUID4,
            sku: UUID4,
    ) -> ProductResponse | None:
        return await self.product.get_by_sku(
            owner=owner,
            sku=sku,
        )

    async def get_by_text(
            self,
            owner: UUID4,
            text: str,
    ) -> list[dict]:
        return await self.product.get_by_text(
            owner=owner,
            text=text,
        )

    async def update_by_id(
            self,
            owner: UUID4,
            product_id: int,
            title: str,
            description: str,
            weight: float,
            price: float,
            custom: dict[str, str | int | bool | list | None] = None,
    ) -> None:
        await self.product.update(
            owner=owner,
            product_id=product_id,
            title=title,
            description=description,
            weight=weight,
            price=price,
            custom=custom,
        )

    async def delete_by_id(
            self,
            owner: UUID4,
            product_id: int,
    ) -> None:
        await self.product.delete(
            owner=owner,
            product_id=product_id,
        )

    async def search_products_by_family_name(
            self,
            owner: UUID4,
            product_family_name: str,
    ) -> list[dict]:
        families: list = [
            fam for fam in await self.family.get_all(owner=owner)
            if fam['name'].lower() == product_family_name.lower()
        ]
        products: list = []

        for fam in families:
            for prod in await self.product.get_all(owner=owner):
                found: bool = await self._has_family(
                    owner=owner,
                    family=fam,
                    product=prod,
                )

                if found:
                    products.append(prod)

        return products
