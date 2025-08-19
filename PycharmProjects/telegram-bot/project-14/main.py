import logging
from typing import Final
from telegram import Update
from telegram.ext import ApplicationBuilder, ContextTypes, CommandHandler
from mongo_client import ExpenseMongoClient
from common import getToken


logging.basicConfig(format='%(asctime)s - %(name)s - %(levelname)s - %(message)s', level=logging.INFO)
logging.getLogger("requests").setLevel(logging.WARNING)
logger = logging.getLogger(__name__)


BOT_TOKEN: Final = getToken()
db_client = ExpenseMongoClient("localhost", 27017)

async def start_command_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await context.bot.send_message(
        chat_id=update.effective_chat.id,
        text="Hello, I'm a bot! Thanks for using me!",
        reply_to_message_id=update.effective_message.id,
    )

async def add_expense_command_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id
    try:
        amount = int(context.args[0])
        category = context.args[1]
        description = ' '.join(context.args[2:])
    except (IndexError, ValueError):
        await context.bot.send_message(
            chat_id=update.effective_chat.id,
            text="Usage: /add_expense <amount> <category> <description>"
        )
        return
    db_client.add_expense(user_id, amount, category, description)
    await context.bot.send_message(
        chat_id=update.effective_chat.id,
        text="Expense added successfully!",
        reply_to_message_id=update.effective_message.id
    )

async def get_expenses_command_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id
    if context.args:
        expenses = db_client.get_expenses_by_category(user_id, context.args[0])
    else:
        expenses = db_client.get_expenses(user_id)
    if not expenses:
        await context.bot.send_message(
            chat_id=update.effective_chat.id,
            text="You have not added any expenses!",
            reply_to_message_id=update.effective_message.id
        )
        return
    text = "Your expenses are:\n"
    for expense in expenses:
        text += f"{expense['amount']} - {expense['category']} - {expense['description']}\n"
    await context.bot.send_message(
        chat_id=update.effective_chat.id,
        text=text,
        reply_to_message_id=update.effective_message.id
    )

async def get_categories_command_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id
    categories = db_client.get_categories(user_id)
    if not categories:
        await context.bot.send_message(
            chat_id=update.effective_chat.id,
            text="You have not added any categories!",
            reply_to_message_id=update.effective_message.id
        )
        return
    text = "Your categories are: " + ', '.join(categories)
    await context.bot.send_message(
        chat_id=update.effective_chat.id,
        text=text,
        reply_to_message_id=update.effective_message.id
    )

async def get_total_expense_command_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id
    total = db_client.get_total_expense(user_id=user_id)
    await context.bot.send_message(
        chat_id=update.effective_chat.id,
        text=f"Your total expenses: {total}",
        reply_to_message_id=update.effective_message.id
    )

async def get_total_expense_by_category_command_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id
    total_expense = db_client.get_total_expense_by_category(user_id=user_id)
    if not total_expense:
        await context.bot.send_message(
            chat_id=update.effective_chat.id,
            text="You have not added any expenses!",
            reply_to_message_id=update.effective_message.id
        )
        return
    text = "Your total expenses by category:\n"
    for item in total_expense:
        category = item['_id']
        expense = item['total']
        text += f"{category}: {expense}\n"
    await context.bot.send_message(
        chat_id=update.effective_chat.id,
        text=text,
        reply_to_message_id=update.effective_message.id
    )

if __name__ == "__main__":
    bot = ApplicationBuilder().token(BOT_TOKEN).build()
    bot.add_handler(CommandHandler("start", start_command_handler))
    bot.add_handler(CommandHandler("add_expense", add_expense_command_handler))
    bot.add_handler(CommandHandler("get_expenses", get_expenses_command_handler))
    bot.add_handler(CommandHandler("get_categories", get_categories_command_handler))
    bot.add_handler(CommandHandler("get_total", get_total_expense_command_handler))
    bot.add_handler(CommandHandler("get_total_by_category", get_total_expense_by_category_command_handler))
    bot.run_polling()
