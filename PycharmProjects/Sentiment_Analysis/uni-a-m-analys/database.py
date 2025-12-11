from telethon import TelegramClient
from pymongo import MongoClient
import asyncio

api_id = 0
api_hash = "REDACTED_TELEGRAM_API_HASH"
phone = "REDACTED_PHONE"
password = "REDACTED_PASSWORD"

client = TelegramClient("session_new", api_id, api_hash)
mongo_client = MongoClient("mongodb://localhost:27017/")
db = mongo_client["telegram_db"]
messages_collection = db["messages"]

async def main():
    await client.start(phone=phone, password=password)
    dialogs = await client.get_dialogs()
    chat = next((d.entity for d in dialogs if "uni A.M." in d.name), None)
    if chat is None:
        return
    #messages_collection.delete_many({})
    messages_dict = {}
    count = 0
    async for message in client.iter_messages(chat):
        messages_dict[message.id] = message
        doc = {
            "id": message.id,
            "sender_id": message.sender_id,
            "from_id": getattr(message.from_id, 'user_id', None) if message.from_id else None,
            "peer_id": getattr(message.peer_id, 'channel_id', None) if message.peer_id else None,
            "text": message.text,
            "message": message.message,
            "date": message.date,
            "media": str(message.media) if message.media else None,
            "reply_to_msg_id": message.reply_to_msg_id,
            "reply_to_text": messages_dict[message.reply_to_msg_id].text if message.reply_to_msg_id in messages_dict else None,
            "entities": str(message.entities) if message.entities else None,
            "views": message.views,
            "forwards": message.forwards,
            "edit_date": message.edit_date,
            "forward": str(message.forward) if message.forward else None,
            "buttons": str(message.buttons) if message.buttons else None,
            "web_preview": str(message.web_preview) if message.web_preview else None,
        }
        messages_collection.update_one({"id": message.id}, {"$set": doc}, upsert=True)
        count += 1
        if count % 100 == 0:
            print(f"📥 {count} messages processed...")
    print(f"✅ {count} messages saved to MongoDB")

asyncio.run(main())
