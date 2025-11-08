import os
from telegram.ext import Application, CommandHandler, MessageHandler, filters
import logging

# --- TOKEN FROM ENV ---
TOKEN = os.environ["TOKEN"]

# --- LOGGING ---
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# --- BOT DATA ---
user_data = {}
sleep_needed = 8
weights = [0.3, 0.25, 0.2, 0.15, 0.1, 0.05, 0.05]

# --- FUNCTIONS ---
def calculate_sleep_debt(sleep_list):
    return sum((sleep_needed - s) * w for s, w in zip(sleep_list, weights))

async def start(update, context):
    user_id = update.effective_user.id
    user_data[user_id] = [8] * 7
    await update.message.reply_text("👋 Welcome to Sleep Debt Bot! Send me how many hours you slept last night.")

async def handle_message(update, context):
    user_id = update.effective_user.id
    msg = update.message.text.strip()

    try:
        hours = float(msg)
        if user_id not in user_data:
            user_data[user_id] = [8] * 7
        user_data[user_id].pop(0)
        user_data[user_id].append(hours)
        debt = calculate_sleep_debt(user_data[user_id])
        await update.message.reply_text(
            f"✅ Logged {hours}h. Your current sleep debt is: {round(debt, 2)} hours."
        )
    except ValueError:
        await update.message.reply_text("❗ Please send a number like 7.5 or 6.")

# --- MAIN ---
def main():
    print("Bot starting…")
    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))
    app.run_polling()

if __name__ == "__main__":
    main()
