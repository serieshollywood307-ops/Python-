import logging
import requests
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, filters, ContextTypes

BOT_TOKEN = "8285571985:AAEQUXPzSm1vhgan0vsIRRA1-JQDHGRZmCI"
RAPIDAPI_KEY = "15e1e5f6f0mshe218df7a8b89394p125ed3jsn30e237011b01" # Yahan apni RapidAPI key dalein

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("🏎 Vehicle Number Bhejein (e.g., UP31Y3888):")

async def get_info(update: Update, context: ContextTypes.DEFAULT_TYPE):
    veh_num = update.message.text.strip().upper().replace(" ", "")
    await update.message.reply_text(f"🔍 Searching details for **{veh_num}**...", parse_mode="Markdown")

    url = "https://vehicle-rc-information.p.rapidapi.com/v1/rc"  # RapidAPI Endpoint
    payload = {"vehicle_number": veh_num}
    headers = {
        "x-rapidapi-key": RAPIDAPI_KEY,
        "x-rapidapi-host": "vehicle-rc-information.p.rapidapi.com",
        "Content-Type": "application/json"
    }

    try:
        res = requests.post(url, json=payload, headers=headers)
        data = res.json()

        if res.status_code == 200 and data.get("status") == "success":
            info = data.get("result", {})
            msg = (
                f"🚘 **Vehicle Details Found!**\n\n"
                f"👤 **Owner:** {info.get('owner_name', 'N/A')}\n"
                f"🏎 **Model:** {info.get('maker_model', 'N/A')}\n"
                f"🏛 **RTO:** {info.get('rto_name', 'N/A')}\n"
                f"⛽ **Fuel:** {info.get('fuel_type', 'N/A')}\n"
                f"📅 **Reg Date:** {info.get('registration_date', 'N/A')}"
            )
            await update.message.reply_text(msg, parse_mode="Markdown")
        else:
            await update.message.reply_text("❌ Details nahi mil sakin. Number check karein ya API limit over ho gayi.")
    except Exception as e:
        await update.message.reply_text("⚠️ Server Error. API key check karein.")

if __name__ == "__main__":
    app = ApplicationBuilder().token(BOT_TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, get_info))
    app.run_polling()

