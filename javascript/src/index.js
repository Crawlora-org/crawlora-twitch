import { groups } from "./operations.js";
import {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
} from "./client.js";

export class TwitchClient extends CrawloraClient {
  constructor(options = {}) {
    super({ ...options, userAgent: options.userAgent ?? "crawlora-twitch-js/0.1.0" });
    this["categoryBanner"] = (...args) => this.request("twitch-category-banner", ...args);
    this["categoryDirectory"] = (...args) => this.request("twitch-category-directory", ...args);
    this["channel"] = (...args) => this.request("twitch-channel", ...args);
    this["channelAbout"] = (...args) => this.request("twitch-channel-about", ...args);
    this["channelBadges"] = (...args) => this.request("twitch-channel-badges", ...args);
    this["channelCollaborators"] = (...args) => this.request("twitch-channel-collaborators", ...args);
    this["channelDrops"] = (...args) => this.request("twitch-channel-drops", ...args);
    this["channelGoals"] = (...args) => this.request("twitch-channel-goals", ...args);
    this["channelGuests"] = (...args) => this.request("twitch-channel-guests", ...args);
    this["channelHomeCarousel"] = (...args) => this.request("twitch-channel-home-carousel", ...args);
    this["channelLeaderboards"] = (...args) => this.request("twitch-channel-leaderboards", ...args);
    this["channelPanels"] = (...args) => this.request("twitch-channel-panels", ...args);
    this["channelShell"] = (...args) => this.request("twitch-channel-shell", ...args);
    this["channelSupportButtons"] = (...args) => this.request("twitch-channel-support-buttons", ...args);
    this["clips"] = (...args) => this.request("twitch-clips", ...args);
    this["schedule"] = (...args) => this.request("twitch-schedule", ...args);
    this["search"] = (...args) => this.request("twitch-search", ...args);
    this["streams"] = (...args) => this.request("twitch-streams", ...args);
    this["team"] = (...args) => this.request("twitch-team", ...args);
    this["topGames"] = (...args) => this.request("twitch-top-games", ...args);
    this["videos"] = (...args) => this.request("twitch-videos", ...args);
    this["vodComments"] = (...args) => this.request("twitch-vod-comments", ...args);
  }
}

export { TwitchClient as Client };
export {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
};
export { groups, operations, operationCount, OperationIds } from "./operations.js";
export const VERSION = "0.1.0";
export default TwitchClient;
