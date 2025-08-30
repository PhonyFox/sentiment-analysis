from splitwise.keyboards import show_members_keyboard, main_menu_keyboard
from splitwise.config import selected_members
from splitwise import database as db
from telegram.ext import ConversationHandler

async def add_expense_equally_handler(update, context):
    query = update.callback_query
    await query.answer()
    group_name = query.data.replace("add_expense_equally_", "", 1)
    keyboard = await show_members_keyboard(group_name, query.from_user.id, context)
    await query.edit_message_text("Select members for equal expense:", reply_markup=keyboard)

async def handle_user_input(update, context):
    user_input = update.message.text
    user_id = update.message.from_user.id

    if user_id in selected_members:
        group_name = selected_members[user_id]["group_name"]
        members = list(selected_members[user_id]["members"])
        try:
            amount = int(user_input)
            debtors = {}
            for member in members:
                debtors[member] = round(amount / len(members))
            group = db.get_group_by_name(group_name)
            group.add_expense(user_id, amount, debtors)
        except ValueError:
            await update.message.reply_text("Please enter a number.")
            return ConversationHandler.END
        await update.message.reply_text("Expense added successfully.", reply_markup=main_menu_keyboard())
        selected_members.pop(user_id, None)
    return ConversationHandler.END
