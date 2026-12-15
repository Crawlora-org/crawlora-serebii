"""Typed Serebii client for the Crawlora hosted API."""

from .platform import SerebiiClient, AsyncSerebiiClient
from .client import CrawloraClientError, CrawloraError, CrawloraNetworkError, CrawloraServerError
from .operations import OPERATION_COUNT, OPERATION_IDS, PLATFORM

Client = SerebiiClient
AsyncClient = AsyncSerebiiClient
__version__ = '0.1.0'
DISPLAY_NAME = 'Serebii'
PLATFORM = 'serebii'
CONTRACT_REVISION = 'sha256:8133b1859b433ab47c328ba7af6a9392c7847d7aec60918a1ca9209fa2f18b8e'

__all__ = [
    "SerebiiClient", "AsyncSerebiiClient", "Client", "AsyncClient",
    "CrawloraError", "CrawloraClientError", "CrawloraServerError", "CrawloraNetworkError",
    "DISPLAY_NAME", "PLATFORM", "CONTRACT_REVISION", "OPERATION_COUNT", "OPERATION_IDS", "__version__",
]
