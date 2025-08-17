from typing import Final
import logging
from telegram import Update
from telegram.ext import Application, ContextTypes, MessageHandler, filters, CommandHandler, ConversationHandler, \
    CallbackContext
from common import getToken
from os import remove

TOKEN: Final = getToken()

CAPTION, IMAGE = range(2)
caption = {}

logging.basicConfig(format='%(asctime)s - %(name)s - %(levelname)s - %(message)s', level=logging.INFO)
logging.getLogger(__name__).setLevel(logging.WARNING)
logger = logging.getLogger(__name__)


async def start_conversation(update: Update, context: ContextTypes.DEFAULT_TYPE) -> int:
    await context.bot.send_message(chat_id=update.effective_chat.id, text="Ok, you just started a conversation, now give me the caption of your image")
    return CAPTION

async def caption_handler(update: Update, context: CallbackContext) -> int:
    caption[update.effective_chat.id] = update.message.text
    await context.bot.send_message(chat_id=update.effective_chat.id, text="Ok, now send me your image")
    return IMAGE

async def image_handler(update: Update, context: ContextTypes.DEFAULT_TYPE) -> int:
    image = await update.message.photo[-1].get_file()
    download = await image.download_to_drive("user.png")
    await context.bot.send_photo(chat_id=update.effective_chat.id,
                                 photo=download,
                                 caption=caption[update.effective_chat.id])
    remove(download)
    return ConversationHandler.END

async def cancel_handler(update: Update, context: ContextTypes.DEFAULT_TYPE) -> int:
    await context.bot.send_message(chat_id=update.effective_chat.id, text="Ok, you just cancelled the conversation")
    return ConversationHandler.END



if __name__ == '__main__':
    app = Application.builder().token(TOKEN).build()

    conv = ConversationHandler(
        entry_points=[CommandHandler("conversation", start_conversation)],
        states={
            CAPTION: [MessageHandler(filters.TEXT, caption_handler)],
            IMAGE: [MessageHandler(filters.PHOTO, image_handler)]
        },
        fallbacks=[MessageHandler(filters.ALL, cancel_handler),],
        allow_reentry=True
    )

    app.add_handler(conv)

    app.run_polling()