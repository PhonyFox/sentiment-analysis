from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes
import logging

BOT_TOKEN = "REDACTED_TELEGRAM_BOT_TOKEN"

# تنظیمات logging
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)
logger = logging.getLogger(__name__)

async def get_username(update: Update, context: ContextTypes.DEFAULT_TYPE):
    args = context.args
    if not args:
        await update.message.reply_text("Please provide user IDs")
        logger.info("No user IDs provided")
        return
    for user_id in args:
        try:
            logger.info(f"Fetching info for user ID: {user_id}")
            user = await context.bot.get_chat(int(user_id))
            username = f"@{user.username}" if user.username else "No username"
            message = f"{user_id} → {username} ({user.first_name} {user.last_name or ''})"
            await update.message.reply_text(message)
            logger.info(f"Success: {message}")
        except Exception as e:
            await update.message.reply_text(f"Error for {user_id}: {e}")
            logger.error(f"Error fetching user {user_id}: {e}")

def main():
    app = ApplicationBuilder().token(BOT_TOKEN).build()
    app.add_handler(CommandHandler("getusername", get_username))
    logger.info("Bot started")
    app.run_polling()

if __name__ == "__main__":
    main()
