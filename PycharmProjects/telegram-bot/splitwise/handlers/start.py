from splitwise.keyboards import main_menu_keyboard

async def start_command_handler(update, context) -> None:
    await update.message.reply_text(
        text="Hi. How can I help you?",
        reply_markup=main_menu_keyboard()
    )
