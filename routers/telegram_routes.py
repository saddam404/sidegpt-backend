from fastapi import APIRouter, Request
from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes
from dotenv import load_dotenv
import os

load_dotenv()  # Load variables from .env

TELEGRAM_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")

if not TELEGRAM_TOKEN:
    raise ValueError("TELEGRAM_BOT_TOKEN missing in .env")

telegram_router = APIRouter()

# Create Telegram bot application
bot_app = Application.builder().token(TELEGRAM_TOKEN).build()


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Hello! Your Agentic AI bot is active!")


# Register handler
bot_app.add_handler(CommandHandler("start", start))


@telegram_router.post("/telegram/webhook")
async def telegram_webhook(request: Request):
    json_data = await request.json()

    update = Update.de_json(json_data, bot_app.bot)
    await bot_app.process_update(update)

    return {"status": "ok"}


# Export router for main.py
router = telegram_router