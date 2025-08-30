from telegram.ext import ContextTypes, ConversationHandler
from splitwise.keyboards import main_menu_keyboard
from splitwise import database as db
from splitwise.config import WAITING_JOIN_ID

async def join_handler(update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    if query.data == "join_group":
        await query.edit_message_text("Enter a group ID")
        return WAITING_JOIN_ID
    return None

async def join_group_handler(update, context: ContextTypes.DEFAULT_TYPE):
    group_id = update.message.text
    group = db.get_group_by_id(group_id)
    if group is None:
        await update.message.reply_text("Group not found.", reply_markup=main_menu_keyboard())
        return ConversationHandler.END

    user_id = update.message.from_user.id
    if not group.is_member(user_id):
        group.add_member(user_id)
        await update.message.reply_text(f"You have been added to the group '{group.group_name}'.",
                                        reply_markup=main_menu_keyboard())
    else:
        await update.message.reply_text("You are already a member of this group.", reply_markup=main_menu_keyboard())
    return ConversationHandler.END
