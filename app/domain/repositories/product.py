# -*- coding: utf-8 -*-

from abc import ABCMeta, abstractmethod
from typing import Any


class ProductRepo(metaclass=ABCMeta):

    @abstractmethod
    async def get_by_id(
            self,
            *args,
            **kwargs,
    ) -> Any:
        raise NotImplementedError

    @abstractmethod
    async def get_all(
            self,
            *args,
            **kwargs,
    ) -> Any:
        raise NotImplementedError

    @abstractmethod
    async def create(
            self,
            *args,
            **kwargs,
    ) -> Any:
        raise NotImplementedError

    @abstractmethod
    async def update(
            self,
            *args,
            **kwargs,
    ) -> Any:
        raise NotImplementedError

    @abstractmethod
    async def delete(
            self,
            *args,
            **kwargs,
    ) -> Any:
        raise NotImplementedError

    @abstractmethod
    async def get_by_sku(
            self,
            *args,
            **kwargs,
    ) -> Any:
        raise NotImplementedError

    @abstractmethod
    async def get_by_text(
            self,
            *args,
            **kwargs,
    ) -> Any:
        raise NotImplementedError
