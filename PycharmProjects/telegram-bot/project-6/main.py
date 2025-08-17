from telegram import Update
from telegram.ext import CommandHandler, ContextTypes, Application
import logging
from common import getToken
from typing import Final

TOKEN: Final = getToken()

logging.basicConfig(format='%(asctime)s - %(name)s - %(levelname)s - %(message)s', level=logging.INFO)
logging.getLogger("requests").setLevel(logging.WARNING)
logger = logging.getLogger(__name__)

async def plus_handler(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    a = int(context.args[0])
    b = int(context.args[1])

    chat_id = update.effective_chat.id
    text=a+b

    await context.bot.send_message(chat_id=chat_id, text=f"{a} + {b} = {text}")

async def multiply_handler(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    a = int(context.args[0])
    b = int(context.args[1])

    chat_id = update.effective_chat.id
    text=a*b

    await context.bot.send_message(chat_id=chat_id, text=f'{a} * {b} = {text}')

async def eval_handler(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    exp = ' '.join(context.args)

    chat_id = update.effective_chat.id
    text=eval(exp)

    await context.bot.send_message(chat_id=chat_id, text=f'{exp} = {text}')


if __name__ == "__main__":
    application = Application.builder().token(TOKEN).build()
    application.add_handler(CommandHandler("add", plus_handler))
    application.add_handler(CommandHandler("mult", multiply_handler))
    application.add_handler(CommandHandler("calc", eval_handler))
    application.run_polling()