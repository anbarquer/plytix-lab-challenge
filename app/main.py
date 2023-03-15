# -*- coding: utf-8 -*-

import uvicorn
from fastapi import FastAPI
from pymongo import MongoClient
from starlette.middleware.cors import CORSMiddleware

from app.api import health
from app.api.v1.router import v1_router
from app.core.config import settings
from app.core.extensions import logger

app = FastAPI(
    version='0.0.1',
    title=settings.PROJECT_NAME,
    openapi_url=f'{settings.OPENAPI_URL}'
)

if settings.BACKEND_CORS_ORIGINS:
    app.add_middleware(
        CORSMiddleware,
        allow_origins=[str(origin) for origin in settings.BACKEND_CORS_ORIGINS],
        allow_credentials=True,
        allow_methods=['*'],
        allow_headers=['*'],
    )

app.include_router(health.router, prefix=settings.HEALTH_CHECK_ENDPOINT, tags=['health'])
app.include_router(v1_router, prefix=settings.API_PREFIX)


@app.on_event('startup')
async def startup_event():
    logger.debug('Starting service...')
    logger.debug('dropping database %s' % settings.MONGODB_DATABASE)
    client = MongoClient(settings.MONGO_DB_URL)
    client.drop_database(settings.MONGODB_DATABASE)
    logger.debug('User management => %s' % settings.USER_MANAGEMENT)


@app.on_event('shutdown')
def shutdown_event():
    pass


if __name__ == '__main__':
    uvicorn.run('main:app', host='0.0.0.0', port=settings.API_PORT, reload=False)  # pragma: no cover
