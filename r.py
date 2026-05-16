from telethon import TelegramClient, events
import requests

api_id = 34400607
api_hash = "1ff44b1544a52887219fdc3e0bd4020f"

group_id = -1003957806540

client = TelegramClient("riddle_bot", api_id, api_hash)

GROQ_API_KEY = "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"

active_answer = None
active_msg_id = None


# =======================
# GENERATE RIDDLE
# =======================
def generate_riddle():
    try:
        r = requests.post(
            "https://api.groq.com/openai/v1/chat/completions",
            headers={
                "Authorization": f"Bearer {GROQ_API_KEY}",
                "Content-Type": "application/json"
            },
            json={
                "model": "llama3-8b-8192",
                "messages": [
                    {
                        "role": "user",
                        "content": "Give a short riddle and answer in format: riddle | answer"
                    }
                ],
                "temperature": 0.7
            },
            timeout=10
        )

        text = r.json()["choices"][0]["message"]["content"]

        if "|" not in text:
            return None, None

        riddle, answer = text.split("|")

        return riddle.strip(), answer.strip().lower()

    except Exception as e:
        print("AI error:", e)
        return None, None


# =======================
# /RIDDLE COMMAND
# =======================
@client.on(events.NewMessage(chats=group_id, pattern="/riddle"))
async def send_riddle(event):
    global active_answer, active_msg_id

    riddle, answer = generate_riddle()

    if not riddle:
        await event.reply("❌ Error generating riddle")
        return

    msg = await event.reply(
        f"🧠 Riddle:\n\n{riddle}\n\nReply to this message with answer!"
    )

    active_answer = answer
    active_msg_id = msg.id


# =======================
# CHECK ANSWER (ONLY YOU)
# =======================
@client.on(events.NewMessage(chats=group_id))
async def check(event):
    global active_answer, active_msg_id

    if not event.is_reply:
        return

    reply = await event.get_reply_message()

    if reply.id != active_msg_id:
        return

    user_ans = event.raw_text.lower().strip()

    if user_ans == active_answer:
        await event.reply("✅ Correct!")
    else:
        await event.reply(f"❌ Wrong! Answer: {active_answer}")


# =======================
# RUN
# =======================
async def main():
    await client.start()
    print("Riddle bot running (solo mode)...")
    await client.run_until_disconnected()

client.loop.run_until_complete(main())