"""Typed Twitch client for the Crawlora hosted API."""

from .platform import TwitchClient, AsyncTwitchClient
from .client import CrawloraClientError, CrawloraError, CrawloraNetworkError, CrawloraServerError
from .operations import OPERATION_COUNT, OPERATION_IDS, PLATFORM

Client = TwitchClient
AsyncClient = AsyncTwitchClient
__version__ = '0.1.0'
DISPLAY_NAME = 'Twitch'
PLATFORM = 'twitch'
CONTRACT_REVISION = 'sha256:565c7ac397b0193dbecd4741363cbd58d52251e02a58604c905d0d226fe3936d'

__all__ = [
    "TwitchClient", "AsyncTwitchClient", "Client", "AsyncClient",
    "CrawloraError", "CrawloraClientError", "CrawloraServerError", "CrawloraNetworkError",
    "DISPLAY_NAME", "PLATFORM", "CONTRACT_REVISION", "OPERATION_COUNT", "OPERATION_IDS", "__version__",
]
