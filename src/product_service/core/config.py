import os
import logging
from dataclasses import dataclass, field
from product_service.core.constants import DEFAULT_LOG_LEVEL


@dataclass
class ProductServiceConfig:
    name: str
    port: int

    @staticmethod
    def from_env() -> 'ProductServiceConfig':
        return ProductServiceConfig(
            os.getenv("SERVICE_NAME"),
            int(os.getenv("SERVICE_PORT"))
        )


LOG_LEVEL = os.environ.get('LOG_LEVEL', DEFAULT_LOG_LEVEL).upper()
LOG_FORMAT = os.environ.get('LOG_FORMAT')


def config_logging():
    logging.basicConfig(level=LOG_LEVEL)
    app_logger = logging.getLogger(__package__)

    if LOG_FORMAT:
        console_handler = logging.StreamHandler()
        console_handler.setLevel(level=LOG_LEVEL)
        formatter = logging.Formatter(LOG_FORMAT)
        console_handler.setFormatter(formatter)
        app_logger.addHandler(console_handler)

    return app_logger


logger = config_logging()
