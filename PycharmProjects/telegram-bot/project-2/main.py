import logging
from common import getToken
from typing import Final
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes, MessageHandler, filters, CallbackContext
from datetime import datetime

TOKEN: Final = getToken()

logging.basicConfig(format='%(asctime)s - %(name)s - %(levelname)s - %(message)s', level=logging.INFO)

async def start_handler(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await update.message.reply_text("Hello, I'm a bot! Thanks for using me!")

async def time_handler(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await update.message.reply_text(datetime.now().strftime("%Y-%m-%d %H:%M:%S"), reply_to_message_id=update.message.message_id)

async def help_handler(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await context.bot.send_message(chat_id=update.message.chat_id, text="I'm a bot! Just for test")

async def repeat_handler(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    chat_id = update.effective_chat.id
    message = update.message

    if context.args:
        text_to_repeat = ' '.join(context.args)
        await context.bot.send_message(
            chat_id=chat_id,
            text=text_to_repeat,
            reply_to_message_id=message.message_id
        )
    else:
        await context.bot.send_message(
            chat_id=chat_id,
            text="Please enter a message to repeat.",
            reply_to_message_id=message.message_id
        )

if __name__ == '__main__':
    app = ApplicationBuilder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start_handler))
    app.add_handler(CommandHandler("repeat", repeat_handler))
    app.add_handler(CommandHandler("time", time_handler))
    app.add_handler(CommandHandler("help", help_handler))
    app.run_polling()