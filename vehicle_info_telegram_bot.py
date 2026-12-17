import asyncio
import logging
import os
import re

import requests
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, filters, ContextTypes

BOT_TOKEN = os.environ.get("TELEGRAM_BOT_TOKEN")
RAPIDAPI_KEY = os.environ.get("RAPIDAPI_KEY")
RAPIDAPI_HOST = "vehicle-rc-information.p.rapidapi.com"
VEHICLE_NUMBER_PATTERN = re.compile(r"^[A-Z0-9]{7,12}$")


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.effective_message:
        await update.effective_message.reply_text(
            "Vehicle lookups are sent to a third-party API. "
            "Only send a registration number you are authorized to look up."
        )


async def get_info(update: Update, context: ContextTypes.DEFAULT_TYPE):
    message = update.effective_message
    if message is None or not message.text:
        return

    vehicle_number = re.sub(r"[\s-]", "", message.text).upper()
    if not VEHICLE_NUMBER_PATTERN.fullmatch(vehicle_number):
        await message.reply_text("Please enter a valid vehicle registration number using letters and digits only.")
        return
    if not RAPIDAPI_KEY:
        await message.reply_text("The bot administrator has not configured the vehicle lookup API.")
        return

    url = f"https://{RAPIDAPI_HOST}/v1/rc"
    payload = {"vehicle_number": vehicle_number}
    headers = {
        "x-rapidapi-key": RAPIDAPI_KEY,
        "x-rapidapi-host": RAPIDAPI_HOST,
        "Content-Type": "application/json",
    }
    try:
        response = await asyncio.to_thread(
            requests.post, url, json=payload, headers=headers, timeout=(5, 10)
        )
        response.raise_for_status()
        data = response.json()
    except (requests.exceptions.RequestException, ValueError):
        await message.reply_text("The vehicle lookup service failed. Please try again later.")
        return

    if not isinstance(data, dict) or data.get("status") != "success":
        await message.reply_text("No details were returned. Check the number or API availability.")
        return

    info = data.get("result")
    if not isinstance(info, dict):
        await message.reply_text("The lookup service returned an unexpected response.")
        return
    msg = (
        "Vehicle details:\n"
        f"Owner: {info.get('owner_name', 'N/A')}\n"
        f"Model: {info.get('maker_model', 'N/A')}\n"
        f"RTO: {info.get('rto_name', 'N/A')}\n"
        f"Fuel: {info.get('fuel_type', 'N/A')}\n"
        f"Registration date: {info.get('registration_date', 'N/A')}"
    )
    await message.reply_text(msg)


def main():
    if not BOT_TOKEN:
        raise SystemExit("Set TELEGRAM_BOT_TOKEN in the environment before starting the bot.")
    if not RAPIDAPI_KEY:
        raise SystemExit("Set RAPIDAPI_KEY in the environment before starting the bot.")
    logging.basicConfig(level=logging.INFO)
    app = ApplicationBuilder().token(BOT_TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, get_info))
    app.run_polling()


if __name__ == "__main__":
    main()
