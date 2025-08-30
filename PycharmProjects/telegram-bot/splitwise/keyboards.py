from telegram import InlineKeyboardButton, InlineKeyboardMarkup
from splitwise import database as db
from config import selected_members

def main_menu_keyboard():
    keyboard = [
        [InlineKeyboardButton(text="Create a new group", callback_data="create_group")],
        [InlineKeyboardButton(text="Show my groups", callback_data="show_groups")],
        [InlineKeyboardButton(text="Join a Group", callback_data="join_group")],
    ]
    return InlineKeyboardMarkup(keyboard)

def show_group_info_keyboard(group_name: str):
    keyboard = [
        [InlineKeyboardButton(text="Add expense equally", callback_data=f"add_expense_equally_{group_name}")],
        [InlineKeyboardButton(text="Add expense unequally", callback_data=f"add_expense_unequally_{group_name}")],
    ]
    return InlineKeyboardMarkup(keyboard)

def show_groups_keyboard(user_id: int):
    keyboard = []
    groups = db.get_user_groups(user_id)
    print(len(groups))
    for group in groups:
        keyboard.append([InlineKeyboardButton(text=group.group_name, callback_data="group_name:" + group.group_name)])
    return InlineKeyboardMarkup(keyboard) if keyboard else None

async def show_members_keyboard(group_name: str, current_user_id: int, context):
    keyboard = []
    group = db.get_group_by_name(group_name)
    members = group.all_members()
    other_members = [m for m in members if m != current_user_id]

    if current_user_id not in selected_members:
        selected_members[current_user_id] = {"group_name": group_name, "members": set()}

    for member in other_members:
        user = await context.bot.get_chat(member)
        name = user.first_name
        prefix = "✅ " if member in selected_members[current_user_id]["members"] else ""
        keyboard.append([InlineKeyboardButton(
            text=f"{prefix}{name}",
            callback_data=f"toggle_member:{group.group_id}:{member}:{current_user_id}"
        )])

    keyboard.append([InlineKeyboardButton(
        text="Confirm selection",
        callback_data=f"confirm_selection:{current_user_id}:{group.group_id}"
    )])

    keyboard.append([InlineKeyboardButton(
        text="Cancel",
        callback_data="cancel"
    )])

    return InlineKeyboardMarkup(keyboard)
