import logging
from uuid import uuid4

import requests
from telegram import Update, InlineQueryResultPhoto
from telegram.ext import Application, CommandHandler, ContextTypes, filters, MessageHandler, InlineQueryHandler
from typing import Final
from common import getToken

TOKEN: Final = getToken()



logging.basicConfig(format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
                    level=logging.INFO)
logging.getLogger("httpx").setLevel(logging.WARNING)
logger = logging.getLogger(__name__)

async def start_handler(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    chat_id = update.message.chat_id
    text = f'Hi {update.effective_user.first_name}!'
    context.bot.send_message(chat_id=chat_id, text=text)

async def echo_handler(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    chat_id = update.message.chat_id
    text = update.message.text
    context.bot.send_message(chat_id=chat_id, text=text, reply_to_message_id=update.message.message_id)

async def fact_handler(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    respond = requests.get("https://uselessfacts.jsph.pl/api/v2/facts/random")
    fact = respond.json()["text"]
    await update.message.reply_text(fact, reply_to_message_id=update.message.message_id)

def delete_facts_job_if_exists(name: str, context: ContextTypes.DEFAULT_TYPE) -> None:
    jobs = context.job_queue.jobs(name)
    for job in jobs:
        job.schedule_removal()

async def facts_handler(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    try:
        a = int(context.args[0])
        if a < 3:
            await update.message.reply_text("Sorry, but I don't know what to do.")
            return
        job_name = str(update.effective_chat.id)
        delete_facts_job_if_exists(job_name, context)
        context.job_queue.run_repeating(
            job_facts_handler,
            interval=a,
            chat_id=update.message.chat_id,
            name=job_name
        )
        await update.message.reply_text("Facts are now available.")
    except (IndexError, ValueError):
        await update.message.reply_text("Sorry, An error occurred.")


async def job_facts_handler(context: ContextTypes.DEFAULT_TYPE) -> None:
    chat_id = context.chat_id
    data = requests.get("https://uselessfacts.jsph.pl/api/facts")
    fact = data.json()["text"]
    await context.bot.send_message(chat_id=chat_id, text=fact)

async def inline_query(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    query = update.inline_query.query
    respond = requests.get("https://thronesapi.com/api/v2/Characters")
    data = respond.json()
    characters = {}
    for character in data:
        characters[character["fullName"]] = character["imageUrl"]
    if not query:
        results = []

        for name, url in characters.items():
            newItem = InlineQueryResultPhoto(
                id=str(uuid4()),
                photo_url=url,
                thumbnail_url=url,
                caption=name,
            )
            results.append(newItem)
    else:
        results = []
        for name, url in characters.items():
            if query in name:
                newItem = InlineQueryResultPhoto(
                    id=str(uuid4()),
                    photo_url=url,
                    thumbnail_url=url,
                    caption=name
                )
                results.append(newItem)
    await update.inline_query.answer(results, auto_pagination=True)

async def unset_facts_job_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    jobs = context.job_queue.get_jobs_by_name(str(update.effective_user.id))
    for job in jobs:
        job.schedule_removal()
    await context.bot.send_message(chat_id=update.effective_chat.id, text="you will no more receive facts")


if __name__ == "__main__":
    application = Application.builder().token(TOKEN).build()
    application.add_handler(CommandHandler("start", start_handler))
    application.add_handler(CommandHandler("fact", fact_handler))
    application.add_handler(CommandHandler("facts", facts_handler))
    application.add_handler(CommandHandler("unset", unset_facts_job_handler))
    application.add_handler(MessageHandler(filters.TEXT, echo_handler))
    application.add_handler(InlineQueryHandler(inline_query))
    application.run_polling()