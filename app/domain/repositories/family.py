# -*- coding: utf-8 -*-

from abc import ABCMeta, abstractmethod
from typing import Any


class FamilyRepo(metaclass=ABCMeta):

    @abstractmethod
    async def authenticate(
            self,
            *args,
            **kwargs,
    ) -> Any:
        raise NotImplementedError

    @abstractmethod
    async def decode_token(
            self,
            *args,
            **kwargs,
    ) -> Any:
        raise NotImplementedError
