# Twitch API endpoint reference and client usage

This reference lists all 22 public Twitch API endpoints exposed by the JavaScript/TypeScript, Python, Go, Ruby, Java, PHP, and Rust clients, including the `@crawlora-org/twitch`, `crawlora-twitch`, and `crawlora-twitch` packages. The clients call Crawlora's hosted API. Set `CRAWLORA_API_KEY` to a key for your Crawlora account before making requests. Service usage is billed under that account. These clients do not run a browser or scrape Twitch locally; Crawlora is independent from and not endorsed by Twitch or its owners.

The package tracks the public API contract revision `sha256:565c7ac397b0193dbecd4741363cbd58d52251e02a58604c905d0d226fe3936d` bundled with release `0.1.0`. Maintainers can preview daily contract updates with the repository's `Sync live API contract` workflow; unchanged contracts do not produce package releases.

All language packages expose the selected public API operations in the bundled contract. JavaScript uses camelCase methods, Python and Rust use snake_case methods. JavaScript, Python, and Rust methods are grouped under `twitch`; Rust uses typed parameter structs and returns the complete HTTP response.

## Examples

The checked-in examples discover current entities or feeds before making the related requests, using parameter names and values supported by the API contract:

- [JavaScript](../examples/javascript.mjs)
- [Python](../examples/python.py)
- [Rust](../rust/examples/quick_start.rs)



## Complete operation reference

Required and optional parameter names below come from this package's generated OpenAPI contract. Path parameters are passed alongside query and body values in the same method argument object/keywords.

| JavaScript | Python | Rust | Endpoint | Parameters | Description |
| --- | --- | --- | --- | --- | --- |
| `categoryBanner` | `category_banner` | `twitch.category_banner` | `GET /twitch/category-banner` | `game` (query, required) | Get a Twitch category's directory banner data |
| `categoryDirectory` | `category_directory` | `twitch.category_directory` | `GET /twitch/category-directory` | `game` (query, required) | Get a Twitch category's directory identity |
| `channel` | `channel` | `twitch.channel` | `GET /twitch/channel` | `login` (query, required) | Get a Twitch channel's profile and live status |
| `channelAbout` | `channel_about` | `twitch.channel_about` | `GET /twitch/channel-about` | `login` (query, required) | Get a Twitch channel's About tab data |
| `channelBadges` | `channel_badges` | `twitch.channel_badges` | `GET /twitch/channel-badges` | `login` (query, required) | List a Twitch channel's chat badge sets |
| `channelCollaborators` | `channel_collaborators` | `twitch.channel_collaborators` | `GET /twitch/channel-collaborators` | `login` (query, required) | Get a Twitch channel's collaboration list |
| `channelDrops` | `channel_drops` | `twitch.channel_drops` | `GET /twitch/channel-drops` | `login` (query, required) | List the drop campaigns of a Twitch channel |
| `channelGoals` | `channel_goals` | `twitch.channel_goals` | `GET /twitch/channel-goals` | `login` (query, required) | List a Twitch channel's active goals |
| `channelGuests` | `channel_guests` | `twitch.channel_guests` | `GET /twitch/channel-guests` | `login` (query, required) | Get a Twitch channel's guest-star session |
| `channelHomeCarousel` | `channel_home_carousel` | `twitch.channel_home_carousel` | `GET /twitch/channel-home-carousel` | `login` (query, required) | Get a Twitch channel's home page carousel data |
| `channelLeaderboards` | `channel_leaderboards` | `twitch.channel_leaderboards` | `GET /twitch/channel-leaderboards` | `login` (query, required) | Get a Twitch channel's weekly supporter leaderboards |
| `channelPanels` | `channel_panels` | `twitch.channel_panels` | `GET /twitch/channel-panels` | `login` (query, required) | List a Twitch channel's info panels |
| `channelShell` | `channel_shell` | `twitch.channel_shell` | `GET /twitch/channel-shell` | `login` (query, required) | Get a Twitch channel's page header data |
| `channelSupportButtons` | `channel_support_buttons` | `twitch.channel_support_buttons` | `GET /twitch/channel-support-buttons` | `login` (query, required) | Get a Twitch channel's support button state |
| `clips` | `clips` | `twitch.clips` | `GET /twitch/clips` | `login` (query, required), `limit` (query, optional), `filter` (query, optional; values: `last_day`, `last_week`, `last_month`, `all_time`) | Get a Twitch channel's clips |
| `schedule` | `schedule` | `twitch.schedule` | `GET /twitch/schedule` | `channel` (query, required), `weeks` (query, optional) | Get a Twitch channel's broadcast schedule |
| `search` | `search` | `twitch.search` | `GET /twitch/search` | `query` (query, required), `limit` (query, optional) | Search Twitch channels and games/categories |
| `streams` | `streams` | `twitch.streams` | `GET /twitch/streams` | `game` (query, required), `limit` (query, optional) | Get the top live streams for a Twitch game/category |
| `team` | `team` | `twitch.team` | `GET /twitch/team` | `team` (query, required) | Get a Twitch team's roster |
| `topGames` | `top_games` | `twitch.top_games` | `GET /twitch/top-games` | `limit` (query, optional) | Get Twitch's top games/categories |
| `videos` | `videos` | `twitch.videos` | `GET /twitch/videos` | `login` (query, required), `limit` (query, optional) | Get a Twitch channel's videos (VODs) |
| `vodComments` | `vod_comments` | `twitch.vod_comments` | `GET /twitch/vod-comments` | `video` (query, required), `offset` (query, optional) | Get a Twitch VOD's chat replay |

## Client forms

- JavaScript: import `TwitchClient` (also exported as `Client`) from `@crawlora-org/twitch`; use `new TwitchClient({ apiKey })` and `await client.method({ ... })`.
- Python: import `TwitchClient` (also exported as `Client`) from `crawlora_twitch`; use `with TwitchClient(api_key=...) as client` and `client.method(...)`.
- Python async class: `AsyncTwitchClient`, used with `async with` and `await`.
- Rust: add `crawlora-twitch` with Cargo; import `Client` and the generated operation parameter struct, then call `client.twitch.<snake_case_method>(params).await`. See the [Rust example](https://github.com/Crawlora-org/crawlora-twitch/blob/main/rust/examples/quick_start.rs).

See the package READMEs for installation details. Keep API keys in environment variables or a secret store; do not commit them.
