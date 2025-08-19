from typing import Final
import logging
from telegram import Update
from telegram.ext import Application, ContextTypes, CommandHandler, CallbackContext
from common import getToken

TOKEN: Final = getToken()

logging.basicConfig(format='%(asctime)s - %(name)s - %(levelname)s - %(message)s', level=logging.INFO)
logging.getLogger("requests").setLevel(logging.WARNING)
logger = logging.getLogger(__name__)

async def start_handler(update: Update, context: CallbackContext) -> None:
    await context.bot.send_message(text="hi")

async def error_handler(update: Update, context: CallbackContext) -> None:
    print(context.error, "on Update:", update)


if __name__ == '__main__':
    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start_handler))
    app.add_error_handler(error_handler)
    app.run_polling()


