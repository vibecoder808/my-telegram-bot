import os
from telegram.ext import Application, MessageHandler, filters

print("🤖 Starting Telegram Bot...")

# Get your settings from GitHub secrets
BOT_TOKEN = os.getenv("BOT_TOKEN")
CHANNEL_ID = int(os.getenv("CHANNEL_ID"))
GROUP_ID = int(os.getenv("GROUP_ID"))

print(f"Channel ID: {CHANNEL_ID}")
print(f"Group ID: {GROUP_ID}")

async def forward_message(update, context):
    """Simply forward messages from channel to group"""
    print(f"📨 New message: {update.message.text[:50] if update.message.text else 'Media'}")
    await update.message.forward(chat_id=GROUP_ID)
    print("✅ Message forwarded!")

# Start the bot
app = Application.builder().token(BOT_TOKEN).build()
app.add_handler(MessageHandler(filters.ALL, forward_message))

print("🚀 Bot is running! Waiting for messages...")
app.run_polling()