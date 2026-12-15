import os

from crawlora_twitch import TwitchClient

api_key = os.environ.get("CRAWLORA_API_KEY")
if not api_key:
    raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")

with TwitchClient(api_key=api_key) as client:
    search = client.search(query='chess', limit=3)
    print('search', search)
    channel = client.channel(login='chess')
    print('channel', channel)
