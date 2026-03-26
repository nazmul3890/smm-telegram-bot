import os
import requests
from telegram import Update
from telegram.ext import Updater, CommandHandler, CallbackContext

BOT_TOKEN = os.getenv("BOT_TOKEN")
API_KEY = os.getenv("API_KEY")
API_URL = os.getenv("API_URL")

def start(update: Update, context: CallbackContext):
    update.message.reply_text("🤖 Bot Ready! Use /order link quantity")

def order(update: Update, context: CallbackContext):
    if len(context.args) != 2:
        update.message.reply_text("Use: /order link quantity")
        return

    link = context.args[0]
    quantity = context.args[1]

    url = f"{API_URL}?key={API_KEY}&action=add&service=1&link={link}&quantity={quantity}"
    res = requests.get(url).json()

    if "order" in res:
        update.message.reply_text(f"✅ Order Done\nID: {res['order']}")
    else:
        update.message.reply_text(f"❌ Error: {res}")

def main():
    updater = Updater(BOT_TOKEN)
    dp = updater.dispatcher

    dp.add_handler(CommandHandler("start", start))
    dp.add_handler(CommandHandler("order", order))

    updater.start_polling()
    updater.idle()

if __name__ == "__main__":
    main()
