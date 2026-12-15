# Twitch clients for Crawlora

Official Crawlora client packages for the hosted Twitch API. Access 22 API endpoints covering channel profiles, categories, live streams, clips, videos, and schedules from JavaScript/TypeScript, Python, Go, Ruby, Java, PHP, and Rust. These clients call Crawlora's hosted API; they do not scrape Twitch locally. Requests use your Crawlora account and `CRAWLORA_API_KEY`; service usage follows your account billing plan. Crawlora is independent from and not affiliated with or endorsed by Twitch or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=twitch-repository-playground) · [Sign up](https://crawlora.net/signup?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=twitch-repository-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=twitch-repository-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=twitch-repository-pricing)

## Language packages

- JavaScript / TypeScript: [`@crawlora-org/twitch`](javascript/README.md)
- Python: [`crawlora-twitch`](python/README.md)
- Go: [`github.com/Crawlora-org/crawlora-twitch`](go.mod)
- Ruby: [`crawlora-twitch`](ruby/README.md)
- Java: [`net.crawlora:crawlora-twitch:0.1.0`](java/README.md)
- PHP: [`crawlora/twitch`](php/README.md)
- Rust: [`crawlora-twitch`](rust/README.md)

For installation and runnable examples, use the README for your language. See the [API endpoint and parameter reference](docs/usage.md) for shared operation details.

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=twitch-repository-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=twitch-repository-console) to get an API key, or read the [API documentation](https://crawlora.net/docs?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=twitch-repository-api-docs). Keep `CRAWLORA_API_KEY` out of source control.

## API coverage and supported endpoints

The seven language clients provide access to all 22 selected public Twitch API operations. Search or browse by endpoint path and operation ID below; the [complete API reference](docs/usage.md) adds parameters, enums, and response details.

| Method | Endpoint | API operation | Description |
| --- | --- | --- | --- |
| `GET` | `/twitch/category-banner` | `twitch-category-banner` | Get a Twitch category's directory banner data |
| `GET` | `/twitch/category-directory` | `twitch-category-directory` | Get a Twitch category's directory identity |
| `GET` | `/twitch/channel` | `twitch-channel` | Get a Twitch channel's profile and live status |
| `GET` | `/twitch/channel-about` | `twitch-channel-about` | Get a Twitch channel's About tab data |
| `GET` | `/twitch/channel-badges` | `twitch-channel-badges` | List a Twitch channel's chat badge sets |
| `GET` | `/twitch/channel-collaborators` | `twitch-channel-collaborators` | Get a Twitch channel's collaboration list |
| `GET` | `/twitch/channel-drops` | `twitch-channel-drops` | List the drop campaigns of a Twitch channel |
| `GET` | `/twitch/channel-goals` | `twitch-channel-goals` | List a Twitch channel's active goals |
| `GET` | `/twitch/channel-guests` | `twitch-channel-guests` | Get a Twitch channel's guest-star session |
| `GET` | `/twitch/channel-home-carousel` | `twitch-channel-home-carousel` | Get a Twitch channel's home page carousel data |
| `GET` | `/twitch/channel-leaderboards` | `twitch-channel-leaderboards` | Get a Twitch channel's weekly supporter leaderboards |
| `GET` | `/twitch/channel-panels` | `twitch-channel-panels` | List a Twitch channel's info panels |
| `GET` | `/twitch/channel-shell` | `twitch-channel-shell` | Get a Twitch channel's page header data |
| `GET` | `/twitch/channel-support-buttons` | `twitch-channel-support-buttons` | Get a Twitch channel's support button state |
| `GET` | `/twitch/clips` | `twitch-clips` | Get a Twitch channel's clips |
| `GET` | `/twitch/schedule` | `twitch-schedule` | Get a Twitch channel's broadcast schedule |
| `GET` | `/twitch/search` | `twitch-search` | Search Twitch channels and games/categories |
| `GET` | `/twitch/streams` | `twitch-streams` | Get the top live streams for a Twitch game/category |
| `GET` | `/twitch/team` | `twitch-team` | Get a Twitch team's roster |
| `GET` | `/twitch/top-games` | `twitch-top-games` | Get Twitch's top games/categories |
| `GET` | `/twitch/videos` | `twitch-videos` | Get a Twitch channel's videos (VODs) |
| `GET` | `/twitch/vod-comments` | `twitch-vod-comments` | Get a Twitch VOD's chat replay |

## License

MIT. See [LICENSE](LICENSE).
