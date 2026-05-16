from telethon import TelegramClient
import asyncio

api_id = 34400607
api_hash = "1ff44b1544a52887219fdc3e0bd4020f"

target_group = "Felix_bhai1"

target_bot = "@KazumiRpgBot"

delay = 1

client = TelegramClient("session", api_id, api_hash)

async def main():
    users = []

    print("Collecting users...")

    async for user in client.iter_participants(target_group):
        if user.username:
            users.append(user.username)

    print(f"Collected {len(users)} users")

    while True:
        for username in users:
            try:
                command = f"/kill @{username}"

                await client.send_message(target_bot, command)

                print("Sent:", command)

                await asyncio.sleep(delay)

            except Exception as e:
                print("Error:", e)

with client:
    client.loop.run_until_complete(main())