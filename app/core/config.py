# -*- coding: utf-8 -*-

import os
from ast import literal_eval
from typing import Union, Optional

from pydantic import BaseSettings, AnyHttpUrl, validator, BaseModel


class Settings(BaseSettings):
    PROJECT_NAME: str = os.environ.get('PROJECT_NAME', 'plytix-product-service')
    API_PREFIX: str = os.environ.get('API_PREFIX', '/api/v1')
    API_PORT: int = int(os.environ.get('API_PORT', '5000'))
    OPENAPI_URL: str = os.environ.get('OPENAPI_URL', '/openapi.json')
    BACKEND_CORS_ORIGINS: list[Union[AnyHttpUrl | str]] = literal_eval(os.environ.get('BACKEND_CORS_ORIGINS', '["*"]'))
    HEALTH_CHECK_ENDPOINT: str = os.environ.get('HEALTH_CHECK_ENDPOINT', '/health-check/')
    MONGODB_HOST: str = os.environ.get('MONGODB_HOST', 'localhost')
    MONGODB_PORT: int = int(os.environ.get('MONGODB_PORT', '27017'))
    MONGODB_DATABASE: str = os.environ.get('MONGODB_DATABASE', 'product-service')
    MONGO_DB_URL: str = os.environ.get('MONGO_DB_URL', 'mongodb://root:root@localhost/?authSource=admin&tls=false')

    IDP_BASE_URL: str = os.environ.get('IDP_BASE_URL', 'http://idp-service')
    IDP_REALM_NAME: str = os.environ.get('IDP_REALM_NAME', 'realm')
    IDP_CLIENT_ID: str = os.environ.get('IDP_CLIENT_ID')
    IDP_CLIENT_SECRET: str = os.environ.get('IDP_CLIENT_SECRET')
    IDP_INTROSPECT_ENDPOINT: str = os.environ.get('IDP_INTROSPECT_ENDPOINT')

    USER_MANAGEMENT: bool = os.environ.get('USER_MANAGEMENT', 'False')

    @validator(
        'BACKEND_CORS_ORIGINS',
        pre=True
    )
    def assemble_string_from_list(
            cls,
            v: Union[str, list[str]],
    ) -> Union[list[str], str]:  # noqa
        if isinstance(v, str) and not v.startswith('['):
            return [i.strip() for i in v.split(',')]
        elif isinstance(v, (list, str)):
            return v
        raise ValueError(v)

    @validator(
        'USER_MANAGEMENT',
        pre=True
    )
    def yaml_type_conversion(
            cls,
            v: Optional[str],
    ) -> bool:
        if v is None:
            return False
        elif isinstance(v, str):
            return True if v == 'True' else False
        raise ValueError(v)

    class Config:
        case_sensitive = True


settings = Settings()


class LogConfig(BaseModel):
    LOGGER_NAME: str = settings.PROJECT_NAME
    LOG_FORMAT: str = '%(levelprefix)s%(name)s:%(asctime)s:%(filename)s:%(lineno)d:%(message)s'
    LOG_LEVEL: str = os.environ.get('LOG_LEVEL', 'DEBUG')

    # Logging config
    version = 1
    disable_existing_loggers = False
    formatters = {
        'default': {
            '()': 'uvicorn.logging.DefaultFormatter',
            'fmt': LOG_FORMAT,
            'datefmt': '%Y-%m-%d %H:%M:%S',
        },
    }
    handlers = {
        'default': {
            'formatter': 'default',
            'class': 'logging.StreamHandler',
            'stream': 'ext://sys.stderr',
        },
        'logfile': {
            'formatter': 'default',
            'class': 'logging.FileHandler',
            'filename': f'{LOGGER_NAME}.log',
            'mode': 'a+',
            'delay': True,
        },
    }
    loggers = {
        settings.PROJECT_NAME: {
            'handlers': [
                'default',  # Add logfile to save logger output to a file
            ],
            'level': LOG_LEVEL
        },
    }


logging_config = LogConfig()
