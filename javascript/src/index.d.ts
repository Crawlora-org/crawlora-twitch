import type {
  CrawloraGeneratedGroups,
  OperationId,
  OperationParamsMap,
  OperationRequestArgs,
  OperationResponseMap
} from "./types.js";

export type CrawloraParams = Record<string, unknown>;
export type CrawloraLogEvent = { event: string; [key: string]: unknown };
export interface CrawloraRequestContext { operationId: string; method: string; url: string; headers: Record<string, string> }
export type CrawloraBeforeRequest = (ctx: CrawloraRequestContext) => void | Promise<void>;
export type CrawloraAfterResponse = (operationId: string, status: number, headers: Record<string, string>, body: unknown) => unknown;

export interface CrawloraClientOptions {
  apiKey?: string;
  jwtToken?: string;
  baseUrl?: string;
  timeout?: number;
  retries?: number;
  retryDelay?: number;
  maxRetryDelay?: number;
  retryStatuses?: Iterable<number>;
  isRetryable?: (status: number, error: CrawloraError) => boolean;
  onRetry?: (attempt: number, error: CrawloraError, delay: number) => void;
  requestId?: boolean;
  idempotencyKeys?: boolean;
  rateLimit?: number;
  maxConcurrency?: number;
  logger?: (event: CrawloraLogEvent) => void;
  beforeRequest?: CrawloraBeforeRequest | Iterable<CrawloraBeforeRequest>;
  afterResponse?: CrawloraAfterResponse | Iterable<CrawloraAfterResponse>;
  headers?: Record<string, string>;
  userAgent?: string | false;
  fetch?: typeof globalThis.fetch;
}

export interface CrawloraRequestOptions {
  headers?: Record<string, string>;
  responseType?: "auto" | "json" | "text" | "stream";
  timeout?: number;
  signal?: AbortSignal;
  retries?: number;
  isRetryable?: (status: number, error: CrawloraError) => boolean;
}

export interface OperationDefinition {
  id: string; method: string; path: string; pathParams: string[];
  queryParams: Array<{ name: string; in?: "query"; collectionFormat?: string; type?: string; required?: boolean; enum?: string[] }>;
  formParams: Array<{ name: string; in?: "formData"; type?: string; required?: boolean; enum?: string[] }>;
  bodyParam?: string; bodyRequired?: boolean; consumes: string[]; produces: string[]; security: string[];
  paginatable?: boolean; cursorParams?: string[];
}

export class CrawloraError extends Error {
  status: number; code?: number; body: unknown; headers: Record<string, string>;
  response?: Response; cause?: unknown; retryable?: boolean; requestId?: string;
}
export class CrawloraClientError extends CrawloraError {}
export class CrawloraServerError extends CrawloraError {}
export class CrawloraNetworkError extends CrawloraError {}

export interface CrawloraPaginateOptions extends CrawloraRequestOptions {
  pageParam?: string; cursorParam?: string; nextCursor?: (page: unknown) => unknown;
  start?: unknown; step?: number; maxPages?: number;
}
export interface CrawloraPaginateItemsOptions extends CrawloraPaginateOptions {
  items?: (page: unknown) => Iterable<unknown>;
}

export class CrawloraClient {
  constructor(options?: CrawloraClientOptions);
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  request<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  operation<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  paginate<I extends OperationId>(operationId: I, params?: OperationParamsMap[I], options?: CrawloraPaginateOptions): AsyncGenerator<OperationResponseMap[I], void, unknown>;
  paginateItems<I extends OperationId>(operationId: I, params?: OperationParamsMap[I], options?: CrawloraPaginateItemsOptions): AsyncGenerator<unknown, void, unknown>;
  [group: string]: unknown;
}
export interface CrawloraClient extends CrawloraGeneratedGroups {}

export class TwitchClient extends CrawloraClient {
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  categoryBanner(params: OperationParamsMap["twitch-category-banner"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  categoryDirectory(params: OperationParamsMap["twitch-category-directory"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  channel(params: OperationParamsMap["twitch-channel"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  channelAbout(params: OperationParamsMap["twitch-channel-about"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  channelBadges(params: OperationParamsMap["twitch-channel-badges"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  channelCollaborators(params: OperationParamsMap["twitch-channel-collaborators"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  channelDrops(params: OperationParamsMap["twitch-channel-drops"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  channelGoals(params: OperationParamsMap["twitch-channel-goals"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  channelGuests(params: OperationParamsMap["twitch-channel-guests"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  channelHomeCarousel(params: OperationParamsMap["twitch-channel-home-carousel"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  channelLeaderboards(params: OperationParamsMap["twitch-channel-leaderboards"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  channelPanels(params: OperationParamsMap["twitch-channel-panels"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  channelShell(params: OperationParamsMap["twitch-channel-shell"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  channelSupportButtons(params: OperationParamsMap["twitch-channel-support-buttons"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  clips(params: OperationParamsMap["twitch-clips"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  schedule(params: OperationParamsMap["twitch-schedule"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  search(params: OperationParamsMap["twitch-search"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  streams(params: OperationParamsMap["twitch-streams"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  team(params: OperationParamsMap["twitch-team"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  topGames(params?: OperationParamsMap["twitch-top-games"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  videos(params: OperationParamsMap["twitch-videos"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  vodComments(params: OperationParamsMap["twitch-vod-comments"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  categoryBanner(params: OperationParamsMap["twitch-category-banner"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  categoryDirectory(params: OperationParamsMap["twitch-category-directory"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  channel(params: OperationParamsMap["twitch-channel"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  channelAbout(params: OperationParamsMap["twitch-channel-about"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  channelBadges(params: OperationParamsMap["twitch-channel-badges"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  channelCollaborators(params: OperationParamsMap["twitch-channel-collaborators"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  channelDrops(params: OperationParamsMap["twitch-channel-drops"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  channelGoals(params: OperationParamsMap["twitch-channel-goals"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  channelGuests(params: OperationParamsMap["twitch-channel-guests"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  channelHomeCarousel(params: OperationParamsMap["twitch-channel-home-carousel"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  channelLeaderboards(params: OperationParamsMap["twitch-channel-leaderboards"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  channelPanels(params: OperationParamsMap["twitch-channel-panels"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  channelShell(params: OperationParamsMap["twitch-channel-shell"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  channelSupportButtons(params: OperationParamsMap["twitch-channel-support-buttons"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  clips(params: OperationParamsMap["twitch-clips"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  schedule(params: OperationParamsMap["twitch-schedule"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  search(params: OperationParamsMap["twitch-search"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  streams(params: OperationParamsMap["twitch-streams"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  team(params: OperationParamsMap["twitch-team"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  topGames(params?: OperationParamsMap["twitch-top-games"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  videos(params: OperationParamsMap["twitch-videos"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  vodComments(params: OperationParamsMap["twitch-vod-comments"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;

  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  categoryBanner(...args: OperationRequestArgs<"twitch-category-banner">): Promise<OperationResponseMap["twitch-category-banner"]>;
  categoryDirectory(...args: OperationRequestArgs<"twitch-category-directory">): Promise<OperationResponseMap["twitch-category-directory"]>;
  channel(...args: OperationRequestArgs<"twitch-channel">): Promise<OperationResponseMap["twitch-channel"]>;
  channelAbout(...args: OperationRequestArgs<"twitch-channel-about">): Promise<OperationResponseMap["twitch-channel-about"]>;
  channelBadges(...args: OperationRequestArgs<"twitch-channel-badges">): Promise<OperationResponseMap["twitch-channel-badges"]>;
  channelCollaborators(...args: OperationRequestArgs<"twitch-channel-collaborators">): Promise<OperationResponseMap["twitch-channel-collaborators"]>;
  channelDrops(...args: OperationRequestArgs<"twitch-channel-drops">): Promise<OperationResponseMap["twitch-channel-drops"]>;
  channelGoals(...args: OperationRequestArgs<"twitch-channel-goals">): Promise<OperationResponseMap["twitch-channel-goals"]>;
  channelGuests(...args: OperationRequestArgs<"twitch-channel-guests">): Promise<OperationResponseMap["twitch-channel-guests"]>;
  channelHomeCarousel(...args: OperationRequestArgs<"twitch-channel-home-carousel">): Promise<OperationResponseMap["twitch-channel-home-carousel"]>;
  channelLeaderboards(...args: OperationRequestArgs<"twitch-channel-leaderboards">): Promise<OperationResponseMap["twitch-channel-leaderboards"]>;
  channelPanels(...args: OperationRequestArgs<"twitch-channel-panels">): Promise<OperationResponseMap["twitch-channel-panels"]>;
  channelShell(...args: OperationRequestArgs<"twitch-channel-shell">): Promise<OperationResponseMap["twitch-channel-shell"]>;
  channelSupportButtons(...args: OperationRequestArgs<"twitch-channel-support-buttons">): Promise<OperationResponseMap["twitch-channel-support-buttons"]>;
  clips(...args: OperationRequestArgs<"twitch-clips">): Promise<OperationResponseMap["twitch-clips"]>;
  schedule(...args: OperationRequestArgs<"twitch-schedule">): Promise<OperationResponseMap["twitch-schedule"]>;
  search(...args: OperationRequestArgs<"twitch-search">): Promise<OperationResponseMap["twitch-search"]>;
  streams(...args: OperationRequestArgs<"twitch-streams">): Promise<OperationResponseMap["twitch-streams"]>;
  team(...args: OperationRequestArgs<"twitch-team">): Promise<OperationResponseMap["twitch-team"]>;
  topGames(...args: OperationRequestArgs<"twitch-top-games">): Promise<OperationResponseMap["twitch-top-games"]>;
  videos(...args: OperationRequestArgs<"twitch-videos">): Promise<OperationResponseMap["twitch-videos"]>;
  vodComments(...args: OperationRequestArgs<"twitch-vod-comments">): Promise<OperationResponseMap["twitch-vod-comments"]>;
}
export { TwitchClient as Client };
export const operations: Record<string, OperationDefinition>;
export const groups: Record<string, Record<string, string>>;
export const operationCount: number;
export const OperationIds: Readonly<Record<string, OperationId>>;
export const VERSION: string;
export * from "./types.js";
export default TwitchClient;
