from telegram import Update
from telegram.ext import ApplicationBuilder, ContextTypes, CommandHandler

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await context.bot.send_message(chat_id=update.effective_chat.id, text="Hello, world!")

async def meow_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await context.bot.send_message(chat_id=update.effective_chat.id, text="meow meow meow meow meow")

if __name__ == '__main__':
    application = ApplicationBuilder().token('REDACTED_TELEGRAM_BOT_TOKEN').build()

    start_handler = CommandHandler('start', start)
    meow_handler = CommandHandler('meow', meow_handler)
    application.add_handler(start_handler)
    application.add_handler(meow_handler)

    application.run_polling()

