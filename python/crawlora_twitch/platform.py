"""Platform-specific convenience clients."""
from __future__ import annotations
from typing import Any
from .client import CrawloraClient
from .async_client import AsyncCrawloraClient

class TwitchClient(CrawloraClient):
    """Synchronous Twitch API client."""
    def __init__(self, *args: Any, **kwargs: Any) -> None:
        kwargs.setdefault('user_agent', 'crawlora-twitch-python/0.1.0')
        super().__init__(*args, **kwargs)

    def category_banner(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('twitch-category-banner', params, response_type=response_type, timeout=timeout, headers=headers)

    def category_directory(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('twitch-category-directory', params, response_type=response_type, timeout=timeout, headers=headers)

    def channel(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('twitch-channel', params, response_type=response_type, timeout=timeout, headers=headers)

    def channel_about(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('twitch-channel-about', params, response_type=response_type, timeout=timeout, headers=headers)

    def channel_badges(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('twitch-channel-badges', params, response_type=response_type, timeout=timeout, headers=headers)

    def channel_collaborators(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('twitch-channel-collaborators', params, response_type=response_type, timeout=timeout, headers=headers)

    def channel_drops(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('twitch-channel-drops', params, response_type=response_type, timeout=timeout, headers=headers)

    def channel_goals(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('twitch-channel-goals', params, response_type=response_type, timeout=timeout, headers=headers)

    def channel_guests(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('twitch-channel-guests', params, response_type=response_type, timeout=timeout, headers=headers)

    def channel_home_carousel(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('twitch-channel-home-carousel', params, response_type=response_type, timeout=timeout, headers=headers)

    def channel_leaderboards(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('twitch-channel-leaderboards', params, response_type=response_type, timeout=timeout, headers=headers)

    def channel_panels(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('twitch-channel-panels', params, response_type=response_type, timeout=timeout, headers=headers)

    def channel_shell(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('twitch-channel-shell', params, response_type=response_type, timeout=timeout, headers=headers)

    def channel_support_buttons(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('twitch-channel-support-buttons', params, response_type=response_type, timeout=timeout, headers=headers)

    def clips(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('twitch-clips', params, response_type=response_type, timeout=timeout, headers=headers)

    def schedule(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('twitch-schedule', params, response_type=response_type, timeout=timeout, headers=headers)

    def search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('twitch-search', params, response_type=response_type, timeout=timeout, headers=headers)

    def streams(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('twitch-streams', params, response_type=response_type, timeout=timeout, headers=headers)

    def team(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('twitch-team', params, response_type=response_type, timeout=timeout, headers=headers)

    def top_games(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('twitch-top-games', params, response_type=response_type, timeout=timeout, headers=headers)

    def videos(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('twitch-videos', params, response_type=response_type, timeout=timeout, headers=headers)

    def vod_comments(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('twitch-vod-comments', params, response_type=response_type, timeout=timeout, headers=headers)

class AsyncTwitchClient(AsyncCrawloraClient):
    """Asynchronous Twitch API client."""
    def __init__(self, *args: Any, **kwargs: Any) -> None:
        kwargs.setdefault('user_agent', 'crawlora-twitch-python/0.1.0')
        super().__init__(*args, **kwargs)

    async def category_banner(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('twitch-category-banner', params, response_type=response_type, timeout=timeout, headers=headers)

    async def category_directory(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('twitch-category-directory', params, response_type=response_type, timeout=timeout, headers=headers)

    async def channel(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('twitch-channel', params, response_type=response_type, timeout=timeout, headers=headers)

    async def channel_about(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('twitch-channel-about', params, response_type=response_type, timeout=timeout, headers=headers)

    async def channel_badges(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('twitch-channel-badges', params, response_type=response_type, timeout=timeout, headers=headers)

    async def channel_collaborators(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('twitch-channel-collaborators', params, response_type=response_type, timeout=timeout, headers=headers)

    async def channel_drops(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('twitch-channel-drops', params, response_type=response_type, timeout=timeout, headers=headers)

    async def channel_goals(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('twitch-channel-goals', params, response_type=response_type, timeout=timeout, headers=headers)

    async def channel_guests(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('twitch-channel-guests', params, response_type=response_type, timeout=timeout, headers=headers)

    async def channel_home_carousel(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('twitch-channel-home-carousel', params, response_type=response_type, timeout=timeout, headers=headers)

    async def channel_leaderboards(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('twitch-channel-leaderboards', params, response_type=response_type, timeout=timeout, headers=headers)

    async def channel_panels(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('twitch-channel-panels', params, response_type=response_type, timeout=timeout, headers=headers)

    async def channel_shell(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('twitch-channel-shell', params, response_type=response_type, timeout=timeout, headers=headers)

    async def channel_support_buttons(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('twitch-channel-support-buttons', params, response_type=response_type, timeout=timeout, headers=headers)

    async def clips(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('twitch-clips', params, response_type=response_type, timeout=timeout, headers=headers)

    async def schedule(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('twitch-schedule', params, response_type=response_type, timeout=timeout, headers=headers)

    async def search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('twitch-search', params, response_type=response_type, timeout=timeout, headers=headers)

    async def streams(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('twitch-streams', params, response_type=response_type, timeout=timeout, headers=headers)

    async def team(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('twitch-team', params, response_type=response_type, timeout=timeout, headers=headers)

    async def top_games(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('twitch-top-games', params, response_type=response_type, timeout=timeout, headers=headers)

    async def videos(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('twitch-videos', params, response_type=response_type, timeout=timeout, headers=headers)

    async def vod_comments(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('twitch-vod-comments', params, response_type=response_type, timeout=timeout, headers=headers)
