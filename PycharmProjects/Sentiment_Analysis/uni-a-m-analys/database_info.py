import json

with open("messages_emotions.json", "r", encoding="utf-8") as f:
    messages = json.load(f)

total_messages = len(messages)
first_msg_id = messages[0]['id'] if messages else None
last_msg_id = messages[-1]['id'] if messages else None

print(f"Total messages: {total_messages}")
print(f"First message ID: {first_msg_id}")
print(f"Last message ID: {last_msg_id}")

from pymongo import MongoClient

mongo_client = MongoClient("mongodb://localhost:27017/")
db = mongo_client["telegram_db"]
messages_collection = db["messages"]

total_messages = messages_collection.count_documents({})
first_msg = messages_collection.find_one(sort=[("date", 1)])
last_msg = messages_collection.find_one(sort=[("date", -1)])

print(f"Total messages: {total_messages}")
print(f"First message ID: {first_msg['id'] if first_msg else None}")
print(f"Last message ID: {last_msg['id'] if last_msg else None}")
