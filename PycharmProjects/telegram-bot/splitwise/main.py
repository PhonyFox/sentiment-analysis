from telegram.ext import ApplicationBuilder, CommandHandler, CallbackQueryHandler, ConversationHandler, MessageHandler, filters
from config import BOT_TOKEN, WAITING_GROUP_NAME, WAITING_JOIN_ID, WAITING_USER_INPUT
from handlers.start import start_command_handler
from handlers.group import create_group_handler, group_name_handler, show_groups_handler, show_group_info
from handlers.join import join_handler, join_group_handler
from handlers.expense import add_expense_equally_handler, handle_user_input
from handlers.member_selection import handle_member_selection
from handlers.common import cancel, button_handler

def main():
    bot = ApplicationBuilder().token(BOT_TOKEN).build()

    create_group_conv_handler = ConversationHandler(
        entry_points=[CallbackQueryHandler(create_group_handler, pattern="create_group")],
        states={
            WAITING_GROUP_NAME: [MessageHandler(filters.TEXT & ~filters.COMMAND, group_name_handler)],
        },
        fallbacks=[CommandHandler("cancel", cancel),
                   MessageHandler(filters.ALL, cancel)],
    )

    join_group_conv_handler = ConversationHandler(
        entry_points=[CallbackQueryHandler(join_handler, pattern="join_group")],
        states={
            WAITING_JOIN_ID: [MessageHandler(filters.TEXT & ~filters.COMMAND, join_group_handler)],
        },
        fallbacks=[CommandHandler("cancel", cancel),
                   MessageHandler(filters.ALL, cancel)],
    )

    member_selection_handler = ConversationHandler(
        entry_points=[CallbackQueryHandler(handle_member_selection, pattern="^(toggle_member|confirm_selection|cancel).*")],
        states={
            WAITING_USER_INPUT: [MessageHandler(filters.TEXT & ~filters.COMMAND, handle_user_input)]
        },
        fallbacks=[CommandHandler("cancel", cancel)],
    )
    bot.add_handler(member_selection_handler)

    bot.add_handler(CommandHandler("start", start_command_handler))
    bot.add_handler(CallbackQueryHandler(show_groups_handler, pattern="show_groups"))
    bot.add_handler(CallbackQueryHandler(show_group_info, pattern="^group_name:.*"))
    bot.add_handler(CallbackQueryHandler(add_expense_equally_handler, pattern="^add_expense_equally_.*"))
    bot.add_handler(create_group_conv_handler)
    bot.add_handler(join_group_conv_handler)
    bot.add_handler(CallbackQueryHandler(button_handler))

    bot.run_polling()

if __name__ == "__main__":
    main()
