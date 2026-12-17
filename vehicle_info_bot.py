import asyncio
import logging
import os
import re

import requests
from bs4 import BeautifulSoup
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, filters, ContextTypes

BOT_TOKEN = os.environ.get("TELEGRAM_BOT_TOKEN")
VEHICLE_NUMBER_PATTERN = re.compile(r"^[A-Z0-9]{7,12}$")


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.effective_message:
        await update.effective_message.reply_text(
            "Vehicle lookup is provided by a third party (carinfo.app). "
            "Only send a registration number you are authorized to look up."
        )


async def fetch_vehicle_details(update: Update, context: ContextTypes.DEFAULT_TYPE):
    message = update.effective_message
    if message is None or not message.text:
        return

    vehicle_number = re.sub(r"[\s-]", "", message.text).upper()
    if not VEHICLE_NUMBER_PATTERN.fullmatch(vehicle_number):
        await message.reply_text("Please enter a valid vehicle registration number using letters and digits only.")
        return

    await message.reply_text(f"Searching for {vehicle_number} via carinfo.app…")
    headers = {"User-Agent": "Mozilla/5.0 (compatible; VehicleInfoBot/1.0)"}
    url = f"https://www.carinfo.app/rc-details/{vehicle_number}"

    try:
        response = await asyncio.to_thread(
            requests.get, url, headers=headers, timeout=(5, 10)
        )
        response.raise_for_status()
    except requests.exceptions.RequestException:
        await message.reply_text("The lookup service could not be reached. Please try again later.")
        return

    soup = BeautifulSoup(response.text, "html.parser")
    rows = soup.find_all("div", class_="rc-detail-card")
    if not rows:
        await message.reply_text(
            "No details were available. The provider may block automated lookups or have changed its page."
        )
        return

    details = [row.get_text(" ", strip=True) for row in rows]
    details = [detail for detail in details if detail]
    await message.reply_text("\n".join(details) if details else "No vehicle details were returned.")


def main():
    if not BOT_TOKEN:
        raise SystemExit("Set TELEGRAM_BOT_TOKEN in the environment before starting the bot.")
    logging.basicConfig(level=logging.INFO)
    app = ApplicationBuilder().token(BOT_TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, fetch_vehicle_details))
    print("Bot is starting…")
    app.run_polling()


if __name__ == "__main__":
    main()
