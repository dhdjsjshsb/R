from telethon import TelegramClient
import asyncio

# API DETAILS
api_id = 34400607
api_hash = "1ff44b1544a52887219fdc3e0bd4020f"

# TARGET BOT
target_bot = "@KazumiRpgBot"

# MESSAGE TO SEND
message = "/crate"

# TIME IN SECONDS
delay = 16

# CLIENT
client = TelegramClient("session", api_id, api_hash)


async def sender():
    while True:
        try:
            await client.send_message(target_bot, message)
            print(f"Sent: {message}")

        except Exception as e:
            print(f"Error: {e}")

        await asyncio.sleep(delay)


async def main():
    print("Userbot Started")
    await sender()


with client:
    client.loop.run_until_complete(main())