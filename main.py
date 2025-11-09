from telethon import TelegramClient, events
from dotenv import load_dotenv
import os

load_dotenv()

api_id = os.getenv("API_ID")
api_hash = os.getenv("API_HASH")
bot_token = os.getenv("BOT_TOKEN")

bot = TelegramClient("bot", api_id, api_hash).start(bot_token=bot_token)


@bot.on(events.ChatAction)
async def handler(event: events.ChatAction.Event):
    if event.user_joined or event.user_added or event.user_left:
        try:
            await event.delete()
            print(f"Deleted join/leave message in chat: {event.chat.title}")
        except Exception as e:
            print(f"Failed to delete message: {e}")


print("Bot is running...")
bot.run_until_disconnected()
