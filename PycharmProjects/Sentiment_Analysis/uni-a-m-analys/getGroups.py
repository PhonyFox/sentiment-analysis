# from telethon import TelegramClient, events
# import asyncio
# import random
#
# api_id = 0
# api_hash = "REDACTED_TELEGRAM_API_HASH"
# phone = "REDACTED_PHONE"
# password = "REDACTED_PASSWORD"
# GROUP_ID = -1002574011574
#
# client = TelegramClient("session_new", api_id, api_hash)
#
# try:
#     import winsound
#     def beep():
#         winsound.Beep(1000, 200)
# except Exception:
#     try:
#         import simpleaudio as sa
#         import numpy as np
#         def beep():
#             fs = 44100
#             duration = 2
#             f = 1000
#             t = np.linspace(0, duration, int(fs * duration), False)
#             note = np.sin(f * t * 2 * np.pi)
#             audio = (note * 32767).astype(np.int16)
#             sa.play_buffer(audio, 1, 2, fs)
#     except Exception:
#         def beep():
#             print('\a', end='', flush=True)
#
# @client.on(events.NewMessage(chats=GROUP_ID))
# async def handler(event):
#     text = event.raw_text or ""
#     if 'جعبه' in text and 'تصویر' in text or 'چالش ریاضی!' in text:
#         print("🔔 Detected message with 'جعبه' and 'تصویر' -> beep!")
#         try:
#             beep()
#         except Exception as e:
#             print("Error playing beep:", e)
#
# async def send_messages():
#     counter = 0
#     while True:
#         await asyncio.sleep(300)
#         await client.send_message(GROUP_ID, random.choice(['مرگ بر آمریکا', "مرگ بر انگلیس", "مرگ بر ضد ولایت فقیه", "مرگ بر اسرائیل"]))
#         counter += 1
#         print("✅ Message sent,", counter)
#         await asyncio.sleep(300 + random.random() * 20)
#
# async def main():
#     await client.start(phone=phone, password=password)
#     await asyncio.gather(client.run_until_disconnected(), send_messages())
#
# if __name__ == "__main__":
#     asyncio.run(main())
# import time
#
# from telethon import TelegramClient, events
# import asyncio
#
# api_id = 0
# api_hash = "REDACTED_TELEGRAM_API_HASH"
# phone = "REDACTED_PHONE"
# password = "REDACTED_PASSWORD"
# BOT_USERNAME = 'seyed_ali_khamenei_bot'
#
# client = TelegramClient("session_new", api_id, api_hash)
#
#
# @client.on(events.NewMessage(chats=BOT_USERNAME))
# async def handler(event):
#     msg = event.message
#     if not msg.buttons:
#         return
#
#     try:
#         buttons = msg.buttons
#
#         # کلیک اول روی "حمله به"
#         clicked = False
#         for i, row in enumerate(buttons):
#             for j, btn in enumerate(row):
#                 btn_text = getattr(btn, "text", "") or str(btn)
#                 if 'حمله به' in btn_text:
#                     await msg.click(i, j)
#                     clicked = True
#                     break
#             if clicked:
#                 break
#         time.sleep(1)  # صبر بعد از کلیک اول
#
#         # دریافت پیام جدید و کلیک دوم روی "حمله"
#         last = await client.get_messages(BOT_USERNAME, limit=1)
#         if last:
#             msg = last[0]
#             buttons = msg.buttons
#             clicked = False
#             for i, row in enumerate(buttons):
#                 for j, btn in enumerate(row):
#                     btn_text = getattr(btn, "text", "") or str(btn)
#                     if 'حمله' in btn_text:
#                         await msg.click(i, j)
#                         clicked = True
#                         break
#                 if clicked:
#                     break
#         time.sleep(1)  # صبر بعد از کلیک دوم
#
#         # ارسال "نور" بعد از کلیک دوم
#         await client.send_message(BOT_USERNAME, "نور")
#         time.sleep(1)  # صبر بعد از ارسال "نور"
#
#         # کلیک سوم روی "بله"
#         last = await client.get_messages(BOT_USERNAME, limit=1)
#         if last:
#             msg = last[0]
#             if msg.buttons:
#                 for i, row in enumerate(msg.buttons):
#                     for j, btn in enumerate(row):
#                         btn_text = getattr(btn, "text", "") or str(btn)
#                         if 'بله' in btn_text:
#                             await msg.click(i, j)
#                             break
#
#         time.sleep(5)  # صبر برای تغییر ربات
#
#     except Exception as e:
#         print(f"Error while handling buttons: {e}")
#
#
# async def send_messages():
#     messages = [
#         "/start",
#         "🛒 فروشگاه",
#         "🚀 موشک‌ها",
#         "✈️ کروز",
#         "نور"
#         "/start",
#         "/attack"
#     ]
#     for msg in messages:
#         await client.send_message(BOT_USERNAME, msg)
#         time.sleep(1)
#
#
# async def main():
#     await client.start(phone=phone, password=password)
#     while True:
#         await send_messages()  # ارسال پیام‌ها
#         time.sleep(6)  # شش ثانیه صبر قبل از اجرای مجدد
#
#
# if __name__ == "__main__":
#     asyncio.run(main())
from telethon import TelegramClient, events
import asyncio
import json
from datetime import datetime

api_id = 0
api_hash = "REDACTED_TELEGRAM_API_HASH"
SESSION_NAME = "session_new"   # session file برای ورود خودکار
BOT_USERNAME = 'datafyrobot'
OUTPUT_FILE = "bot_messages.txt"

client = TelegramClient(SESSION_NAME, api_id, api_hash)

def serialize_buttons(buttons):
    """
    تبدیل دکمه‌ها به لیست لیست از متن‌شون (اگر موجود باشه).
    """
    if not buttons:
        return None
    rows = []
    for row in buttons:
        row_texts = []
        for b in row:
            text = getattr(b, "text", None)
            if text is None:
                # fallback: str(b)
                try:
                    text = str(b)
                except Exception:
                    text = ""
            row_texts.append(text)
        rows.append(row_texts)
    return rows

def serialize_message(msg):
    """
    تولید یک دیکشنری ساده از پیام برای ذخیره‌ی JSON.
    """
    data = {
        "id": msg.id,
        "date": msg.date.isoformat() if getattr(msg, "date", None) else None,
        "sender_id": getattr(msg, "from_id", None).user_id if getattr(msg, "from_id", None) else None,
        "text": getattr(msg, "raw_text", None) or getattr(msg, "message", None) or "",
        "reply_to_msg_id": getattr(msg, "reply_to_msg_id", None),
        "buttons": serialize_buttons(getattr(msg, "buttons", None)),
        "has_media": bool(getattr(msg, "media", None)),
        "media_type": type(msg.media).__name__ if getattr(msg, "media", None) else None
    }
    return data

def append_json_line(obj, filename=OUTPUT_FILE):
    """
    اضافه کردن یک شیء JSON به فایل (هر خط یک JSON).
    """
    with open(filename, "a", encoding="utf-8") as f:
        f.write(json.dumps(obj, ensure_ascii=False))
        f.write("\n")

@client.on(events.NewMessage(chats=BOT_USERNAME))
async def new_message_handler(event):
    try:
        msg = event.message
        data = serialize_message(msg)
        append_json_line(data)
        print(f"[{datetime.now().isoformat()}] Saved new message id={data['id']}")
    except Exception as e:
        print("Error in new_message_handler:", e)

async def dump_history(limit=None):
    """
    گرفتن تاریخچه‌ی پیام‌ها از بات و ذخیره‌شان.
    limit: None => تمام تاریخچه (توجه: ممکن است خیلی طول بکشد)،
           عدد => حداکثر آن تعداد پیام
    """
    print("Fetching history from bot...")
    messages = []
    async for m in client.iter_messages(BOT_USERNAME, limit=limit):
        messages.append(m)
    # حالا معکوس کن تا از قدیمی -> جدید بنویسه (اختیاری)
    for m in reversed(messages):
        try:
            data = serialize_message(m)
            append_json_line(data)
        except Exception as e:
            print("Error while writing history message:", e)
    print(f"Saved {len(messages)} historical messages.")

async def main():
    # نکته‌ی امنیتی: از قرار دادن رمز در کد خودداری کن.
    # await client.start() به طور تعاملی شماره و کد/رمز 2FA را می‌پرسد در صورت نیاز.
    print("Starting client... (it will prompt for login/code if needed)")
    await client.start()
    print("Client started.")

    # ابتدا تاریخچه را استخراج و ذخیره کن (limit=None => همه پیام‌ها)
    await dump_history(limit=None)  # اگر نمی‌خواهی همه را بگیری، یک عدد مثل 500 بگذار

    # سپس listener اضافه شده (با دکوراتور بالا) پیام‌های جدید را ذخیره می‌کند
    print("Listening for new messages. Press Ctrl+C to stop.")
    await client.run_until_disconnected()

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("Stopped by user.")
