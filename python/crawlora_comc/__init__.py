"""Typed COMC client for the Crawlora hosted API."""

from .platform import COMCClient, AsyncCOMCClient
from .client import CrawloraClientError, CrawloraError, CrawloraNetworkError, CrawloraServerError
from .operations import OPERATION_COUNT, OPERATION_IDS, PLATFORM

Client = COMCClient
AsyncClient = AsyncCOMCClient
__version__ = '0.1.0'
DISPLAY_NAME = 'COMC'
PLATFORM = 'comc'
CONTRACT_REVISION = 'sha256:f344e477d306c4007d0dbdcdd32b8b97c5b0fcf62fa3c91a96379f2ee9704643'

__all__ = [
    "COMCClient", "AsyncCOMCClient", "Client", "AsyncClient",
    "CrawloraError", "CrawloraClientError", "CrawloraServerError", "CrawloraNetworkError",
    "DISPLAY_NAME", "PLATFORM", "CONTRACT_REVISION", "OPERATION_COUNT", "OPERATION_IDS", "__version__",
]
