import { TwitchClient } from "../src/index.js";

const client = new TwitchClient({ apiKey: "test-key" });
void client.categoryBanner({"game": "sample"});
void client.request("twitch-category-banner", {"game": "sample"});
const streamResponse: Promise<Response> = client.request("twitch-category-banner", {"game": "sample"}, { responseType: "stream" });
const operationStream: Promise<Response> = client.operation("twitch-category-banner", {"game": "sample"}, { responseType: "stream" });
const directStream: Promise<Response> = client.categoryBanner({"game": "sample"}, { responseType: "stream" });
void streamResponse; void operationStream; void directStream;
void client.request("twitch-category-banner", {"game": "sample"}, { responseType: "text" });
const rawText: Promise<string> = client.request("twitch-category-banner", {"game": "sample"}, { responseType: "text" });
void rawText;


void client.topGames();
void client.request("twitch-top-games");
// @ts-expect-error The selected operation requires its documented params.
void client.categoryBanner();
