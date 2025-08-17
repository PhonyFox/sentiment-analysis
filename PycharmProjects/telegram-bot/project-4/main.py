from typing import Final
import logging
from telegram import Update
from telegram.ext import ApplicationBuilder, ContextTypes, CommandHandler, MessageHandler, filters, CallbackContext
from common import getToken


TOKEN: Final = getToken()

logging.basicConfig(format="%(asctime)s - %(name)s - %(levelname)s - %(message)s", level=logging.INFO)

logging.getLogger("httpx").setLevel(logging.WARNING)

logger = logging.getLogger(__name__)


async def say_hello(context: CallbackContext) -> None:
    job = context.job
    await context.bot.send_message(
        text="Hello:",
        chat_id=job.chat_id
    )


async def say_hello_handler(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    a = int(context.args[0])
    if a < 5:
        await context.bot.send_message(chat_id=update.effective_chat.id, text="Please enter a number greater than or equal to 5")
        return

    job_name = str(update.effective_chat.id)

    context.job_queue.run_repeating(
        say_hello,
        chat_id=update.effective_chat.id,
        interval=a,
        name=job_name
    )
    await context.bot.send_message(
        chat_id=update.effective_chat.id,
        text="Ok!"
    )

async def unset_handler(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    job = context.job_queue.get_jobs_by_name(str(update.effective_chat.id))
    for j in job:
        j.schedule_removal()
    await context.bot.send_message(chat_id=update.effective_chat.id, text="interrupted")

if __name__ == "__main__":
    app = ApplicationBuilder().token(TOKEN).build()
    app.add_handler(CommandHandler("hello", say_hello_handler))
    app.add_handler(CommandHandler("unset", unset_handler))
    app.run_polling()