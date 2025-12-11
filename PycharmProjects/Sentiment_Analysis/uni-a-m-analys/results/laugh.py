from pymongo import MongoClient
from collections import Counter
import matplotlib.pyplot as plt
import os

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

all_messages = list(messages_collection.find({}))
id_to_sender = {msg["id"]: msg.get("sender_id") for msg in all_messages}

os.makedirs("plots/laughs_pie", exist_ok=True)

user_laughs_on_others = {uid: Counter() for uid in user_mapping}

for msg in all_messages:
    text = msg.get("text") or msg.get("message") or ""
    sender_id = msg.get("sender_id")
    reply_to = msg.get("reply_to_msg_id")

    if sender_id in user_mapping and reply_to and "😂" in text:
        original_sender = id_to_sender.get(reply_to)
        if original_sender in user_mapping:
            user_laughs_on_others[sender_id][original_sender] += text.count("😂")

for uid, counter in user_laughs_on_others.items():
    if counter:
        labels = [user_mapping[k] for k in counter.keys()]
        sizes = list(counter.values())
        plt.figure(figsize=(6, 6))
        plt.pie(sizes, labels=labels, autopct='%1.1f%%', startangle=140)
        plt.title(f"Laugh Distribution by {user_mapping[uid]}")
        plt.tight_layout()
        plt.savefig(f"plots/laughs_pie/{user_mapping[uid]}_laugh_distribution.png", dpi=300)
        plt.close()

