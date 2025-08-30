from splitwise.config import selected_members, WAITING_USER_INPUT
from splitwise import database as db
from splitwise.keyboards import main_menu_keyboard, show_members_keyboard

async def handle_member_selection(update, context):
    query = update.callback_query
    await query.answer()
    data = query.data.split(":")
    action = data[0]

    if action == "toggle_member":
        group_id = data[1]
        member_id = int(data[2])
        current_user_id = int(data[3])

        if member_id in selected_members[current_user_id]["members"]:
            selected_members[current_user_id]["members"].remove(member_id)
        else:
            selected_members[current_user_id]["members"].add(member_id)

        group = db.get_group_by_id(group_id)
        new_keyboard = await show_members_keyboard(group.group_name, current_user_id, context)
        await query.edit_message_reply_markup(reply_markup=new_keyboard)

    elif action == "confirm_selection":
        await query.edit_message_text("Enter the amount:")
        return WAITING_USER_INPUT

    elif action == "cancel":
        await query.edit_message_text("Main Menu:", reply_markup=main_menu_keyboard())
        selected_members.pop(query.from_user.id, None)
