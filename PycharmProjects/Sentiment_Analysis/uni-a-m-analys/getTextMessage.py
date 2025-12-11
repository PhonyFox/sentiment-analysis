from pymongo import MongoClient
import re

mongo_client = MongoClient("mongodb://localhost:27017/")
db = mongo_client["telegram_db"]
messages_collection = db["messages"]

def has_real_text(text):
    if not text:
        return False
    return bool(re.search(r"[A-Za-zآ-ی0-9]", text))

text_messages = messages_collection.find({})

with open("text_messages.txt", "w", encoding="utf-8") as f:
    for msg in text_messages:
        text = msg.get("text") or msg.get("message")
        if has_real_text(text):
            msg_id = msg.get("id")
            line = f"{msg_id} → {text}\n"
            f.write(line)

print("✅ Text messages with real content saved to text_messages.txt")
