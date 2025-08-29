import logging
from typing import Final
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ApplicationBuilder, ContextTypes, CommandHandler, ConversationHandler, CallbackQueryHandler, MessageHandler, filters
from common import getToken
import database as db



BOT_TOKEN: Final = getToken()
logging.basicConfig(format='%(asctime)s - %(name)s - %(levelname)s - %(message)s', level=logging.INFO)
logging.getLogger("requests").setLevel(logging.WARNING)
logger = logging.getLogger(__name__)

WAITING_GROUP_NAME, WAITING_JOIN_ID, WAITING_EXPENSE_MEMBER = range(3)

def main_menu_keyboard():
    keyboard = [
        [InlineKeyboardButton(text="Create a new group", callback_data="create_group")],
        [InlineKeyboardButton(text="Show my groups", callback_data="show_groups")],
        [InlineKeyboardButton(text="Join a Group", callback_data="join_group")],
    ]
    return InlineKeyboardMarkup(keyboard)

def show_groups_keyboard(user_id: int):
    keyboard = []
    groups = db.get_user_groups(user_id)
    for group in groups:
        keyboard.append([InlineKeyboardButton(text=group.group_name, callback_data="group_name:" + group.group_name)])
    return InlineKeyboardMarkup(keyboard) if keyboard else None

async def show_groups_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    user_id = query.from_user.id
    groups_keyboard = show_groups_keyboard(user_id)
    if groups_keyboard:
        await query.edit_message_text("Your groups:", reply_markup=groups_keyboard)
    else:
        await query.edit_message_text("You have no group", reply_markup=main_menu_keyboard())


async def start_command_handler(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await update.message.reply_text(
        text="Hi. How can I help you?",
        reply_markup=main_menu_keyboard()
    )

async def create_group_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    data = query.data
    if data == "create_group":
        await query.edit_message_text("Enter a group name")
        return WAITING_GROUP_NAME
    return None

async def button_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    data = query.data
    if data == "back_to_main_menu":
        await query.edit_message_text("Main Menu:", reply_markup=main_menu_keyboard())

async def join_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    data = query.data
    if data == "join_group":
        await query.edit_message_text("Enter a group ID")
        return WAITING_JOIN_ID
    return None

async def group_name_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    group_name = update.message.text
    user = update.message.from_user
    if db.is_there_this_group(group_name):
        await update.message.reply_text("This group is already in use.")
        return WAITING_GROUP_NAME
    db.add_group(group_name, user.id)
    await update.message.reply_text(f"Group '{group_name}' created.")
    await update.message.reply_text("Main Menu:", reply_markup=main_menu_keyboard())
    print(db.get_group_by_name(group_name).group_id)
    return ConversationHandler.END


async def join_group_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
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

from telegram.helpers import escape_markdown

async def show_group_info(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    data = query.data
    group_name = data.replace("group_name:", "", 1)
    group = db.get_group_by_name(group_name)

    if group:
        admin = await context.bot.get_chat(group.group_owner_id)
        if admin.username:
            admin_link = f"[{escape_markdown(admin.first_name, version=2)}](https://t.me/{admin.username})"
        else:
            admin_link = f"[{escape_markdown(admin.first_name, version=2)}](tg://user?id={admin.id})"

        members = []
        for p in group.all_members():
            user = await context.bot.get_chat(p)
            if user.username:
                link = f"[{escape_markdown(user.first_name, version=2)}](https://t.me/{user.username})"
            else:
                link = f"[{escape_markdown(user.first_name, version=2)}](tg://user?id={user.id})"
            members.append(link)

        text = f"*Group name:* {escape_markdown(group.group_name, version=2)}\n*Admin:* {admin_link}\n"

        other_members = [m for m in members if m != admin_link]
        if other_members:
            text += "\n*Other members:*\n"
            for index, member in enumerate(other_members, start=1):
                text += f"{index}\\- {member}\n"
        else:
            text += "\nThis group has no other members\\."

        await query.edit_message_text(
            text=text,
            parse_mode="MarkdownV2",
            disable_web_page_preview=True,
            reply_markup=InlineKeyboardMarkup(
                [[InlineKeyboardButton("Back to main Menu", callback_data="back_to_main_menu")]]
            ),
        )






async def cancel(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Canceled", reply_markup=main_menu_keyboard())
    return ConversationHandler.END





if __name__ == '__main__':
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

    bot.add_handler(CommandHandler("start", start_command_handler))
    bot.add_handler(CallbackQueryHandler(show_groups_handler, pattern="show_groups"))
    bot.add_handler(CallbackQueryHandler(show_group_info, pattern="^group_name:.*"))
    bot.add_handler(create_group_conv_handler)
    bot.add_handler(join_group_conv_handler)
    bot.add_handler(CallbackQueryHandler(button_handler))
    bot.run_polling()
