from splitwise.keyboards import main_menu_keyboard
from telegram.ext import ConversationHandler

async def cancel(update, context):
    await update.message.reply_text("Canceled", reply_markup=main_menu_keyboard())
    return ConversationHandler.END

async def button_handler(update, context):
    query = update.callback_query
    await query.answer()
    if query.data == "back_to_main_menu":
        await query.edit_message_text("Main Menu:", reply_markup=main_menu_keyboard())
