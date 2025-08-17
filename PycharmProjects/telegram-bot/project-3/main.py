import logging
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes, MessageHandler, filters, CallbackContext
from typing import Final
from common import getToken

TOKEN: Final = getToken()

logging.basicConfig(format='%(asctime)s - %(name)s - %(levelname)s - %(message)s', level=logging.INFO)

async def message_handler(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    chat_id = update.message.chat_id
    text = update.message.text.upper()
    await context.bot.send_message(chat_id=chat_id, text=text, reply_to_message_id=update.message.message_id)

async def sticker_handler(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    sticker = update.message.sticker
    chat_id = update.message.chat_id
    if sticker:
        await context.bot.send_sticker(chat_id=chat_id, sticker=sticker.file_id, reply_to_message_id=update.message.message_id)
    else:
        await context.bot.send_message(chat_id=chat_id, text="You need to send a sticker.")




if __name__ == '__main__':
    app = ApplicationBuilder().token(TOKEN).build()
    app.add_handler(MessageHandler(filters.TEXT, message_handler))
    app.add_handler(MessageHandler(filters.Sticker.ALL, sticker_handler))
    app.run_polling()