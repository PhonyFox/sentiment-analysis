from telegram import Update
from telegram.ext import ContextTypes, ConversationHandler
from splitwise.keyboards import main_menu_keyboard, show_groups_keyboard, show_group_info_keyboard
from splitwise import database as db
from splitwise.config import WAITING_GROUP_NAME
from telegram.helpers import escape_markdown

async def create_group_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    if query.data == "create_group":
        await query.edit_message_text("Enter a group name")
        return WAITING_GROUP_NAME
    return None

async def group_name_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    group_name = update.message.text
    user = update.message.from_user
    if db.is_there_this_group(group_name):
        await update.message.reply_text("This group is already in use.")
        return WAITING_GROUP_NAME
    db.add_group(group_name, user.id)
    print(len(db.get_user_groups(user.id)))
    print(user.id)
    await update.message.reply_text(f"Group '{group_name}' created.")
    await update.message.reply_text("Main Menu:", reply_markup=main_menu_keyboard())
    return ConversationHandler.END

async def show_groups_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    user_id = query.from_user.id
    groups_keyboard = show_groups_keyboard(user_id)
    print(user_id)
    if groups_keyboard:
        await query.edit_message_text("Your groups:", reply_markup=groups_keyboard)
    else:
        try:
            await query.edit_message_text("You have no group", reply_markup=main_menu_keyboard())
        except Exception as e:
            print("Error at edit_message_text:", e)

async def show_group_info(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    group_name = query.data.replace("group_name:", "", 1)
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
            reply_markup=show_group_info_keyboard(group_name)
        )
