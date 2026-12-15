# Crawlora Twitch JavaScript Client Operations

Generated from `openapi/public.json`. Deprecated, admin, and internal operations are excluded from this SDK contract.

Total operations: `22`

| Group | SDK method | Operation ID | HTTP | Params | Auth | Response | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| twitch | `twitch.categoryBanner` | `twitch-category-banner` | `GET /twitch/category-banner` | `game` (query string required) | `ApiKeyAuth` | `TwitchCategoryBannerResponse` |  |
| twitch | `twitch.categoryDirectory` | `twitch-category-directory` | `GET /twitch/category-directory` | `game` (query string required) | `ApiKeyAuth` | `TwitchCategoryDirectoryResponse` |  |
| twitch | `twitch.channel` | `twitch-channel` | `GET /twitch/channel` | `login` (query string required) | `ApiKeyAuth` | `TwitchChannelResponse` |  |
| twitch | `twitch.channelAbout` | `twitch-channel-about` | `GET /twitch/channel-about` | `login` (query string required) | `ApiKeyAuth` | `TwitchChannelAboutResponse` |  |
| twitch | `twitch.channelBadges` | `twitch-channel-badges` | `GET /twitch/channel-badges` | `login` (query string required) | `ApiKeyAuth` | `TwitchChannelBadgesResponse` |  |
| twitch | `twitch.channelCollaborators` | `twitch-channel-collaborators` | `GET /twitch/channel-collaborators` | `login` (query string required) | `ApiKeyAuth` | `TwitchChannelCollaboratorsResponse` |  |
| twitch | `twitch.channelDrops` | `twitch-channel-drops` | `GET /twitch/channel-drops` | `login` (query string required) | `ApiKeyAuth` | `TwitchChannelDropsResponse` |  |
| twitch | `twitch.channelGoals` | `twitch-channel-goals` | `GET /twitch/channel-goals` | `login` (query string required) | `ApiKeyAuth` | `TwitchChannelGoalsResponse` |  |
| twitch | `twitch.channelGuests` | `twitch-channel-guests` | `GET /twitch/channel-guests` | `login` (query string required) | `ApiKeyAuth` | `TwitchChannelGuestsResponse` |  |
| twitch | `twitch.channelHomeCarousel` | `twitch-channel-home-carousel` | `GET /twitch/channel-home-carousel` | `login` (query string required) | `ApiKeyAuth` | `TwitchChannelHomeCarouselResponse` |  |
| twitch | `twitch.channelLeaderboards` | `twitch-channel-leaderboards` | `GET /twitch/channel-leaderboards` | `login` (query string required) | `ApiKeyAuth` | `TwitchChannelLeaderboardsResponse` |  |
| twitch | `twitch.channelPanels` | `twitch-channel-panels` | `GET /twitch/channel-panels` | `login` (query string required) | `ApiKeyAuth` | `TwitchChannelPanelsResponse` |  |
| twitch | `twitch.channelShell` | `twitch-channel-shell` | `GET /twitch/channel-shell` | `login` (query string required) | `ApiKeyAuth` | `TwitchChannelShellResponse` |  |
| twitch | `twitch.channelSupportButtons` | `twitch-channel-support-buttons` | `GET /twitch/channel-support-buttons` | `login` (query string required) | `ApiKeyAuth` | `TwitchChannelSupportButtonsResponse` |  |
| twitch | `twitch.clips` | `twitch-clips` | `GET /twitch/clips` | `login` (query string required)<br>`limit` (query number)<br>`filter` (query "last_day" \| "last_week" \| "last_month" \| "all_time") | `ApiKeyAuth` | `TwitchClipsResponse` |  |
| twitch | `twitch.schedule` | `twitch-schedule` | `GET /twitch/schedule` | `channel` (query string required)<br>`weeks` (query number) | `ApiKeyAuth` | `TwitchScheduleResponse` |  |
| twitch | `twitch.search` | `twitch-search` | `GET /twitch/search` | `query` (query string required)<br>`limit` (query number) | `ApiKeyAuth` | `TwitchSearchResponse` |  |
| twitch | `twitch.streams` | `twitch-streams` | `GET /twitch/streams` | `game` (query string required)<br>`limit` (query number) | `ApiKeyAuth` | `TwitchStreamsResponse` |  |
| twitch | `twitch.team` | `twitch-team` | `GET /twitch/team` | `team` (query string required) | `ApiKeyAuth` | `TwitchTeamResponse` |  |
| twitch | `twitch.topGames` | `twitch-top-games` | `GET /twitch/top-games` | `limit` (query number) | `ApiKeyAuth` | `TwitchTopGamesResponse` |  |
| twitch | `twitch.videos` | `twitch-videos` | `GET /twitch/videos` | `login` (query string required)<br>`limit` (query number) | `ApiKeyAuth` | `TwitchVideosResponse` |  |
| twitch | `twitch.vodComments` | `twitch-vod-comments` | `GET /twitch/vod-comments` | `video` (query string required)<br>`offset` (query number) | `ApiKeyAuth` | `TwitchVodCommentsResponse` |  |
