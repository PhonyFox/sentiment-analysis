from pymongo import MongoClient
from collections import defaultdict

user_mapping = {
    620466760: "Reza",
    1084920840: "Mohsen",
    425993711: "Mahdi",
    1100545558: "Amirkia",
    100199183: "Ali",
    578610290: "Soli",
    499604471: "Aryan",
    1224982814: "Amir",
    1055195785: "Phony"
}

mongo_client = MongoClient("mongodb://localhost:27017/")
db = mongo_client["telegram_db"]
messages_collection = db["messages"]

# دیکشنری برای جمع تعداد ایموجی‌ها و تعداد پیام‌ها
emoji_count_total = defaultdict(int)
emoji_msg_count = defaultdict(int)

for msg in messages_collection.find():
    text = msg.get("text") or msg.get("message") or ""
    sender_id = msg.get("sender_id")
    if sender_id in user_mapping and "😂" in text:
        count = text.count("😂")
        emoji_count_total[sender_id] += count
        emoji_msg_count[sender_id] += 1

print("Average number of 😂 per message for each user:")
for uid in user_mapping:
    if emoji_msg_count[uid] > 0:
        avg = emoji_count_total[uid] / emoji_msg_count[uid]
        print(f"{user_mapping[uid]}: {avg:.2f} 😂 per message")
    else:
        print(f"{user_mapping[uid]}: 0 😂 per message")
