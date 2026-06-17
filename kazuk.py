from telethon import TelegramClient
import asyncio

# Your API credentials
api_id = 34400607
api_hash = "1ff44b1544a52887219fdc3e0bd4020f"

# Group username
GROUP = "+3sW8NQ6d9FVlNTY1"

client = TelegramClient("session", api_id, api_hash)

async def auto_send():
    while True:
        try:
            await client.send_message(GROUP, "/kill @DestroyerX10")
            await client.send_message(GROUP, "/revive @DestroyerX10")

            print("Commands sent successfully")

        except Exception as e:
            print("Error:", e)

        # 5 minutes
        await asyncio.sleep(300)

with client:
    client.loop.run_until_complete(auto_send())