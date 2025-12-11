import re
from pymongo import MongoClient

mongo_client = MongoClient("mongodb://localhost:27017/")
db = mongo_client["telegram_db"]
messages_collection = db["messages"]

with open("translate.txt", "r", encoding="utf-8") as f:
    text = f.read()

pattern = re.compile(r"(\d+)\s*→\s*(.*?)(?=\n\d+\s*→|$)", re.DOTALL)
translations = {int(m.group(1)): m.group(2).strip() for m in pattern.finditer(text)}

count = 0
for msg_id, translation in translations.items():
    result = messages_collection.update_one(
        {"id": msg_id},
        {"$set": {"translation": translation}}
    )
    count += result.modified_count

print(f"{count} messages updated")
