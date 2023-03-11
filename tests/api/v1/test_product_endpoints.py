# -*- coding: utf-8 -*-

from functools import partial
from unittest import mock

import pytest
from fastapi import status
from httpx import AsyncClient, Response

from app.core.config import settings
from app.main import app


@pytest.mark.asyncio
async def test_get_all():
    ...


@pytest.mark.asyncio
async def test_method_not_allowed():
    ...