from telethon import TelegramClient
import json

api_id = 0
api_hash = "REDACTED_TELEGRAM_API_HASH"
SESSION_NAME = "session_new"
OUTPUT_FILE = "user_info.txt"

client = TelegramClient(SESSION_NAME, api_id, api_hash)


def save_user_info(user_info):
    """
    ذخیره اطلاعات کاربر در یک فایل.
    """
    with open(OUTPUT_FILE, "a", encoding="utf-8") as file:
        file.write(json.dumps(user_info, ensure_ascii=False, indent=4))
        file.write("\n")


def extract_user_ids_from_file(input_file):
    """
    استخراج آیدی‌های عددی از فایل `bot_messages.txt`.
    """
    user_ids = []
    with open(input_file, "r", encoding="utf-8") as file:
        for line in file:
            try:
                data = json.loads(line.strip())
                # استخراج آیدی عددی از متن پیام
                text = data.get("text", "")
                if "📌 ایدی عددی :" in text:
                    # پیدا کردن آیدی عددی پس از "📌 ایدی عددی :"
                    start_idx = text.find("📌 ایدی عددی :") + len("📌 ایدی عددی :")
                    end_idx = text.find("\n", start_idx)
                    user_id = int(text[start_idx:end_idx].strip())
                    user_ids.append(user_id)
            except json.JSONDecodeError as e:
                print(f"Error decoding JSON: {e}")
            except Exception as e:
                print(f"Error processing message: {e}")
    return user_ids


async def get_user_info(user_id):
    """
    دریافت اطلاعات کاربر از طریق آیدی عددی.
    """
    try:
        user = await client.get_entity(user_id)

        # گرفتن اطلاعات از کاربر
        user_info = {
            "id": user.id,
            "first_name": user.first_name,
            "last_name": user.last_name,
            "username": user.username,
            "phone": user.phone,
            "status": str(user.status) if user.status else "None"
        }

        # ذخیره اطلاعات در فایل
        save_user_info(user_info)
        print(f"User info saved for user ID: {user_id}")

    except Exception as e:
        print(f"Error getting user info for {user_id}: {e}")


async def main():
    await client.start()

    # خواندن آیدی‌ها از فایل `bot_messages.txt`
    input_file = "bot_messages.txt"
    user_ids = extract_user_ids_from_file(input_file)

    for user_id in user_ids:
        await get_user_info(user_id)


if __name__ == "__main__":
    import asyncio

    asyncio.run(main())
