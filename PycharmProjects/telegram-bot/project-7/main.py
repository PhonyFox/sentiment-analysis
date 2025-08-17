from typing import Final
import logging
from telegram import Update, InlineQueryResultArticle, InputTextMessageContent
from telegram.ext import Application, ContextTypes, InlineQueryHandler
from telegram.constants import ParseMode
from common import getToken
from uuid import uuid4
from html import escape

TOKEN: Final = getToken()

logging.basicConfig(format='%(asctime)s - %(name)s - %(levelname)s - %(message)s', level=logging.INFO)
logging.getLogger("httpx").setLevel(logging.WARNING)
logger = logging.getLogger(__name__)


async def inline_query_handler(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    query = update.inline_query.query
    if query is None:
        return

    result = [
        InlineQueryResultArticle(
            id=str(uuid4()),
            title="Caps",
            input_message_content=InputTextMessageContent(query.upper()),
        ),
        InlineQueryResultArticle(
            id=str(uuid4()),
            title="Bold",
            input_message_content=InputTextMessageContent(
                f'<b>{escape(query)}</b>', parse_mode=ParseMode.HTML
            )
        ),
        InlineQueryResultArticle(
            id=str(uuid4()),
            title="Italic",
            input_message_content=InputTextMessageContent(
                f'<i>{escape(query)}</i>', parse_mode=ParseMode.HTML
            )
        ),
    ]

    await update.inline_query.answer(result)


if __name__ == "__main__":
    app = Application.builder().token(TOKEN).build()
    app.add_handler(InlineQueryHandler(inline_query_handler))
    app.run_polling()
