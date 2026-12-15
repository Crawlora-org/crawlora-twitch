# crawlora-twitch — Twitch API client for Python

Python client for Crawlora's hosted Twitch API. It exposes 22 API endpoints covering channel profiles, categories, live streams, clips, videos, and schedules. Requests go to [Crawlora](https://crawlora.net/?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=twitch-python-homepage); the package does not run a browser or scrape
Twitch locally. A Crawlora account and `CRAWLORA_API_KEY` are required,
and API use is billed under your Crawlora account. Crawlora is independent from and not endorsed by
Twitch or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=twitch-python-playground) · [Sign up](https://crawlora.net/signup?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=twitch-python-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=twitch-python-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=twitch-python-pricing)

## Install

```sh
python -m pip install crawlora-twitch
```

## Get an API key

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=twitch-python-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=twitch-python-console) for API-key setup. Set your key in the shell before running the client:

```sh
export CRAWLORA_API_KEY="your-crawlora-api-key"
```

## Use

Save this example as `example.py`, then run `python example.py` after installing the package and setting your API key.

```python
import os

from crawlora_twitch import TwitchClient

api_key = os.environ.get("CRAWLORA_API_KEY")
if not api_key:
    raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")

with TwitchClient(api_key=api_key) as client:
    result_1 = client.search(query='chess', limit=3)
    print(result_1)
    result_2 = client.channel(login='chess')
    print(result_2)
```

The package also exports `Client` as an alias for `TwitchClient`. Operation
methods are available directly in snake_case and through the `twitch`
group. The async package client is `AsyncTwitchClient`; see the [online
endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-twitch/blob/main/docs/usage.md) and [runnable example](https://github.com/Crawlora-org/crawlora-twitch/blob/main/examples/python.py).

### Async usage

The package also exports `AsyncClient` for asynchronous requests:

```python
import asyncio
import os

from crawlora_twitch import AsyncClient

async def main():
    api_key = os.environ.get("CRAWLORA_API_KEY")
    if not api_key:
        raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")
    async with AsyncClient(api_key=api_key) as client:
        result_1 = await client.search(query='chess', limit=3)
        print(result_1)

asyncio.run(main())
```

See the [runnable example](https://github.com/Crawlora-org/crawlora-twitch/blob/main/examples/python.py) for a complete usage example.

## Supported Twitch API endpoints

This package exposes every route below through direct snake_case methods and the `twitch` group. See the [endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-twitch/blob/main/docs/usage.md) for complete input details.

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

## Configuration

Pass your key through `api_key` or read `CRAWLORA_API_KEY` from the environment.
Keep credentials out of source control and logs. Requests go to Crawlora's
hosted API.
