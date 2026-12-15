import { TwitchClient } from "../javascript/src/index.js";

const apiKey = process.env.CRAWLORA_API_KEY;
if (!apiKey) throw new Error("Set CRAWLORA_API_KEY before running this example.");
const client = new TwitchClient({ apiKey });

  const search = await client.search({ query: "chess", limit: 3 });
  console.log("search", search);
  const channel = await client.channel({ login: "chess" });
  console.log("channel", channel);
