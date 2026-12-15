# Crawlora Twitch Rust SDK Operations

Generated from `openapi/public.json`. Deprecated, admin, and internal operations are excluded from this SDK contract.

Total operations: `22`

| Group | SDK method | Operation ID | HTTP | Params | Auth | Response | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| twitch | `twitch.category_banner` | `twitch-category-banner` | `GET /twitch/category-banner` | `game` (query String required) | `ApiKeyAuth` | `TwitchCategoryBannerResponse` |  |
| twitch | `twitch.category_directory` | `twitch-category-directory` | `GET /twitch/category-directory` | `game` (query String required) | `ApiKeyAuth` | `TwitchCategoryDirectoryResponse` |  |
| twitch | `twitch.channel` | `twitch-channel` | `GET /twitch/channel` | `login` (query String required) | `ApiKeyAuth` | `TwitchChannelResponse` |  |
| twitch | `twitch.channel_about` | `twitch-channel-about` | `GET /twitch/channel-about` | `login` (query String required) | `ApiKeyAuth` | `TwitchChannelAboutResponse` |  |
| twitch | `twitch.channel_badges` | `twitch-channel-badges` | `GET /twitch/channel-badges` | `login` (query String required) | `ApiKeyAuth` | `TwitchChannelBadgesResponse` |  |
| twitch | `twitch.channel_collaborators` | `twitch-channel-collaborators` | `GET /twitch/channel-collaborators` | `login` (query String required) | `ApiKeyAuth` | `TwitchChannelCollaboratorsResponse` |  |
| twitch | `twitch.channel_drops` | `twitch-channel-drops` | `GET /twitch/channel-drops` | `login` (query String required) | `ApiKeyAuth` | `TwitchChannelDropsResponse` |  |
| twitch | `twitch.channel_goals` | `twitch-channel-goals` | `GET /twitch/channel-goals` | `login` (query String required) | `ApiKeyAuth` | `TwitchChannelGoalsResponse` |  |
| twitch | `twitch.channel_guests` | `twitch-channel-guests` | `GET /twitch/channel-guests` | `login` (query String required) | `ApiKeyAuth` | `TwitchChannelGuestsResponse` |  |
| twitch | `twitch.channel_home_carousel` | `twitch-channel-home-carousel` | `GET /twitch/channel-home-carousel` | `login` (query String required) | `ApiKeyAuth` | `TwitchChannelHomeCarouselResponse` |  |
| twitch | `twitch.channel_leaderboards` | `twitch-channel-leaderboards` | `GET /twitch/channel-leaderboards` | `login` (query String required) | `ApiKeyAuth` | `TwitchChannelLeaderboardsResponse` |  |
| twitch | `twitch.channel_panels` | `twitch-channel-panels` | `GET /twitch/channel-panels` | `login` (query String required) | `ApiKeyAuth` | `TwitchChannelPanelsResponse` |  |
| twitch | `twitch.channel_shell` | `twitch-channel-shell` | `GET /twitch/channel-shell` | `login` (query String required) | `ApiKeyAuth` | `TwitchChannelShellResponse` |  |
| twitch | `twitch.channel_support_buttons` | `twitch-channel-support-buttons` | `GET /twitch/channel-support-buttons` | `login` (query String required) | `ApiKeyAuth` | `TwitchChannelSupportButtonsResponse` |  |
| twitch | `twitch.clips` | `twitch-clips` | `GET /twitch/clips` | `login` (query String required)<br>`limit` (query i64)<br>`filter` (query String enum{last_day, last_week, last_month, all_time}) | `ApiKeyAuth` | `TwitchClipsResponse` |  |
| twitch | `twitch.schedule` | `twitch-schedule` | `GET /twitch/schedule` | `channel` (query String required)<br>`weeks` (query i64) | `ApiKeyAuth` | `TwitchScheduleResponse` |  |
| twitch | `twitch.search` | `twitch-search` | `GET /twitch/search` | `query` (query String required)<br>`limit` (query i64) | `ApiKeyAuth` | `TwitchSearchResponse` |  |
| twitch | `twitch.streams` | `twitch-streams` | `GET /twitch/streams` | `game` (query String required)<br>`limit` (query i64) | `ApiKeyAuth` | `TwitchStreamsResponse` |  |
| twitch | `twitch.team` | `twitch-team` | `GET /twitch/team` | `team` (query String required) | `ApiKeyAuth` | `TwitchTeamResponse` |  |
| twitch | `twitch.top_games` | `twitch-top-games` | `GET /twitch/top-games` | `limit` (query i64) | `ApiKeyAuth` | `TwitchTopGamesResponse` |  |
| twitch | `twitch.videos` | `twitch-videos` | `GET /twitch/videos` | `login` (query String required)<br>`limit` (query i64) | `ApiKeyAuth` | `TwitchVideosResponse` |  |
| twitch | `twitch.vod_comments` | `twitch-vod-comments` | `GET /twitch/vod-comments` | `video` (query String required)<br>`offset` (query i64) | `ApiKeyAuth` | `TwitchVodCommentsResponse` |  |
