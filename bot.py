#!/usr/bin/env python3
"""EchoTelegramBot
A minimal bot that echoes any text message.
"""
import os
import sys
from telegram import Update
from telegram.ext import ApplicationBuilder, ContextTypes, MessageHandler, filters

TOKEN = os.getenv("TELEGRAM_TOKEN")
if not TOKEN:
    sys.stderr.write("Error: TELEGRAM_TOKEN environment variable not set.\n")
    sys.exit(1)

async def echo(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Echo the received text message."""
    await context.bot.send_message(chat_id=update.effective_chat.id, text=update.message.text)

if __name__ == "__main__":
    app = ApplicationBuilder().token(TOKEN).build()
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, echo))
    print("Bot started. Press Ctrl+C to stop.")
    app.run_polling()
