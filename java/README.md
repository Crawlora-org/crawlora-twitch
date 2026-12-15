# Crawlora Twitch API client for Java

The official Java client for Crawlora's hosted Twitch API. It exposes 22 endpoints covering channel profiles, categories, live streams, clips, videos, and schedules. Requests use your `x-api-key`; the client does not connect to the upstream site directly.

[Try in Playground](https://crawlora.net/playground?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=twitch-java-playground) · [Sign up](https://crawlora.net/signup?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=twitch-java-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=twitch-java-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=twitch-java-pricing)

## Install

```xml
<dependency>
  <groupId>net.crawlora</groupId>
  <artifactId>crawlora-twitch</artifactId>
  <version>0.1.0</version>
</dependency>
```

## Use

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=twitch-java-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=twitch-java-console) to get an API key.

```java
import net.crawlora.twitch.Client;
import java.time.Duration;
import java.util.Map;

try (Client client = new Client(System.getenv("CRAWLORA_API_KEY"))) {
    Object result = client.search(Map.ofEntries(Map.entry("query", "chess"), Map.entry("limit", 3)));
    System.out.println(result);
}
```

Each operation has a direct method that accepts the parameters documented for that endpoint. Use `client.request(operationId, params)` for generic dispatch. `Client.OPERATION_IDS`, `Client.OPERATION_COUNT`, `client.getOperationIds()`, and `client.getOperationCount()` describe this platform's operations only.

For custom hosted API routing and timeouts, use `new Client(apiKey, baseUrl, Duration.ofSeconds(20))`. Text responses are returned as `String`; JSON responses are parsed into Java maps, lists, and scalar values.

## Supported Twitch API endpoints

Browse every route included in this Java package. The [endpoint reference](https://github.com/Crawlora-org/crawlora-twitch/blob/main/docs/usage.md) also lists parameters and response details.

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

## Links

- [Crawlora](https://crawlora.net/?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=twitch-java-homepage)
- [Crawlora platform clients](https://github.com/Crawlora-org/crawlora-twitch)
- [API documentation](https://crawlora.net/docs?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=twitch-java-api-docs)
