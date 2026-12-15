# Crawlora Twitch API client for Ruby (`crawlora-twitch`)

This Ruby gem calls Crawlora's hosted Twitch API at `https://api.crawlora.net/api/v1`. It exposes 22 endpoints covering channel profiles, categories, live streams, clips, videos, and schedules; it does not call or scrape Twitch directly. Requests require your Crawlora API key and use your account's service plan.

[Try in Playground](https://crawlora.net/playground?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=twitch-ruby-playground) · [Sign up](https://crawlora.net/signup?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=twitch-ruby-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=twitch-ruby-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=twitch-ruby-pricing)

## Install

```ruby
gem "crawlora-twitch"
```

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=twitch-ruby-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=twitch-ruby-console) to get an API key, and set `CRAWLORA_API_KEY` before running the client:

```ruby
require "json"
require "crawlora/twitch"

client = Crawlora::Twitch::Client.new
result = client.request("twitch-search", JSON.parse("{\"query\": \"chess\", \"limit\": 3}"))
puts result
client.close
```

Use an operation-specific method for normal calls. `request(operation_id, params = {}, response_type: :auto)` is available for every operation. `response_type: :text` returns raw response text. This gem includes 22 API operations.

```ruby
client = Crawlora::Twitch::Client.new(api_key: ENV.fetch("CRAWLORA_API_KEY"), timeout: 30)
# client.<operation_method>(<endpoint parameters>)
client.close
```

Client options include `api_key`, `base_url`, and `timeout`. Ruby stdlib provides the HTTP and JSON support.

## Supported Twitch API endpoints

Browse every route included in this gem. The [endpoint reference](https://github.com/Crawlora-org/crawlora-twitch/blob/main/docs/usage.md) includes parameter and response details.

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

See [Crawlora](https://crawlora.net/?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=twitch-ruby-homepage), the [API documentation](https://crawlora.net/docs?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=twitch-ruby-api-docs), and [the package repository](https://github.com/Crawlora-org/crawlora-twitch) for account setup, the API operation reference, and release history.
