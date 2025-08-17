from typing import Final
import logging
from telegram import Update
from telegram.ext import Application, ContextTypes, MessageHandler, filters, CommandHandler, ConversationHandler
from common import getToken

import os
os.makedirs("photos", exist_ok=True)


TOKEN: Final = getToken()

logging.basicConfig(format='%(asctime)s - %(name)s - %(levelname)s - %(message)s', level=logging.INFO)
logging.getLogger("requests").setLevel(logging.WARNING)
logger = logging.getLogger(__name__)

GENDER, PHOTO, BIO = range(3)

async def start_command_handler(update: Update, context: ContextTypes.DEFAULT_TYPE) -> int:
    text = ("Hi, I'm here to find out more information about you."
            "You can /cancel me at any time you want.\n\n"
            "Are you a Boy or a Girl?")
    chat_id = update.effective_chat.id
    await context.bot.send_message(chat_id=chat_id, text=text, reply_to_message_id=update.effective_message.message_id)
    return GENDER


async def gender_message_handler(update: Update, context: ContextTypes.DEFAULT_TYPE) -> int:
    text = ("Okay, Now can you please send me a photo of your self."
            "If you don't want to do that, you can /skip this state.")
    chat_id = update.effective_chat.id
    await context.bot.send_message(chat_id=chat_id, text=text, reply_to_message_id=update.effective_message.message_id)
    return PHOTO

async def photo_message_handler(update: Update, context: ContextTypes.DEFAULT_TYPE) -> int:
    image = await update.message.photo[-1].get_file()
    await image.download_to_drive(f"photos/user_{update.effective_user.id}.jpg")
    text = "Okay, Now can you please send me a bio about yourself."
    chat_id = update.effective_chat.id
    await context.bot.send_message(chat_id=chat_id, text=text, reply_to_message_id=update.effective_message.message_id)
    return BIO

async def skip_photo_command_handler(update: Update, context: ContextTypes.DEFAULT_TYPE) -> int:
    text = "Okay, let's skip the photo. Now can you please send me a bio about yourself."
    chat_id = update.effective_chat.id
    await context.bot.send_message(chat_id=chat_id, text=text, reply_to_message_id=update.effective_message.message_id)
    return BIO

async def bio_message_handler(update: Update, context: ContextTypes.DEFAULT_TYPE) -> int:
    text = "Thank you! I hope we can talk again some day."
    chat_id = update.effective_chat.id
    await context.bot.send_message(chat_id=chat_id, text=text, reply_to_message_id=update.effective_message.message_id)
    return ConversationHandler.END

async def cancel_command_handler(update: Update, context: ContextTypes.DEFAULT_TYPE) -> int:
    text = "Bye! I hope we can talk again some day."
    chat_id = update.effective_chat.id
    await context.bot.send_message(chat_id=chat_id, text=text, reply_to_message_id=update.effective_message.message_id)
    return ConversationHandler.END

if __name__ == '__main__':
    app = Application.builder().token(TOKEN).build()

    conv = ConversationHandler(
        entry_points=[CommandHandler("start", start_command_handler)],
        states={
            GENDER: [
                MessageHandler(
                    filters.TEXT & ~filters.COMMAND, gender_message_handler
                )
            ],
            PHOTO: [
                MessageHandler(filters.PHOTO, photo_message_handler),
                CommandHandler("skip", skip_photo_command_handler),
            ],
            BIO: [
                MessageHandler(filters.TEXT & ~filters.COMMAND, bio_message_handler),
            ],
        },
        fallbacks=[
            CommandHandler("cancel", cancel_command_handler),
        ],
        allow_reentry=True,
    )

    app.add_handler(conv)
    app.run_polling()