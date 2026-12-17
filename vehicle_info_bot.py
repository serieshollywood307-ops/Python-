import logging
import requests
from bs4 import BeautifulSoup
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, filters, ContextTypes

# Telegram BotFather se mila token yahan dalein
BOT_TOKEN = "8285571985:AAEQUXPzSm1vhgan0vsIRRA1-JQDHGRZmCI"

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🏎 **Vehicle Info Bot Ready!**\n\n"
        "Kisi bhi gadi ka number bhejein (e.g., `UP31AB1234` ya `DL01A1234`):",
        parse_mode="Markdown"
    )

async def fetch_vehicle_details(update: Update, context: ContextTypes.DEFAULT_TYPE):
    veh_num = update.message.text.strip().upper().replace(" ", "").replace("-", "")
    await update.message.reply_text(f"🔍 Searching details for **{veh_num}**...", parse_mode="Markdown")

    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/115.0.0.0 Safari/537.36"
    }

    # Public RTO Info Provider Web Scraping Endpoint
    url = f"https://www.carinfo.app/rc-details/{veh_num}"

    try:
        res = requests.get(url, headers=headers, timeout=10)
        
        if res.status_code == 200:
            soup = BeautifulSoup(res.text, 'html.parser')
            
            # Webpage se data parse karne ki koshish
            rows = soup.find_all("div", class_="rc-detail-card") # Scraper structure
            
            if not rows:
                # Alternate Public Fallback Response
                response_text = (
                    f"📋 **Vehicle Number:** `{veh_num}`\n\n"
                    f"⚠️ *Direct info scrape blocks detected on public portal.*\n"
                    f"Official RTO policy se privacy rehti hai, isliye RapidAPI free key best kam karti hai."
                )
            else:
                details = []
                for row in rows:
                    details.append(row.text.strip())
                response_text = "\n".join(details)

            await update.message.reply_text(response_text, parse_mode="Markdown")
        else:
            await update.message.reply_text("❌ Gadi ka record nahi mila ya number galat hai.")

    except Exception as e:
        await update.message.reply_text("⚠️ Request timeout ya network error. Dobara try karein.")

if __name__ == "__main__":
    app = ApplicationBuilder().token(BOT_TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, fetch_vehicle_details))
    
    print("Bot chalu ho gaya hai...")
    app.run_polling()

