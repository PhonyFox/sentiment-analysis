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

os.makedirs("plots/replies", exist_ok=True)
os.makedirs("plots/laughs", exist_ok=True)

# ---------------- Replies ----------------
reply_counter = Counter()
for msg in all_messages:
    reply_to = msg.get("reply_to_msg_id")
    if reply_to:
        sender_id = id_to_sender.get(reply_to)
        if sender_id in user_mapping:
            reply_counter[sender_id] += 1

top_replies = [(user_mapping[uid], count) for uid, count in reply_counter.items()]
top_replies.sort(key=lambda x: x[1], reverse=True)

if top_replies:
    users, counts = zip(*top_replies)
    plt.figure(figsize=(10,6))
    plt.bar(users, counts, color='skyblue')
    plt.ylabel("Number of Replies Received")
    plt.title("Replies Received per User")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig("plots/replies/replies_received.png", dpi=300)
    plt.close()

# ---------------- Laughs ----------------
laugh_counter_sent = Counter()
laugh_counter_received = Counter()
for msg in all_messages:
    text = msg.get("text") or msg.get("message") or ""
    sender_id = msg.get("sender_id")
    if sender_id in user_mapping and "😂" in text:
        laugh_counter_sent[sender_id] += 1  # هر پیام حاوی خنده فقط یک واحد
    reply_to = msg.get("reply_to_msg_id")
    if reply_to:
        original_sender = id_to_sender.get(reply_to)
        if original_sender in user_mapping and "😂" in text:
            laugh_counter_received[original_sender] += 1  # هر پیام حاوی خنده فقط یک واحد

# Laughs sent
top_sent = [(user_mapping[uid], count) for uid, count in laugh_counter_sent.items()]
top_sent.sort(key=lambda x: x[1], reverse=True)
if top_sent:
    users, counts = zip(*top_sent)
    plt.figure(figsize=(10,6))
    plt.bar(users, counts, color='orange')
    plt.ylabel("Number of Laughs Sent (per message)")
    plt.title("Laughs Sent per User")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig("plots/laughs/laughs_sent.png", dpi=300)
    plt.close()

# Laughs received
top_received = [(user_mapping[uid], count) for uid, count in laugh_counter_received.items()]
top_received.sort(key=lambda x: x[1], reverse=True)
if top_received:
    users, counts = zip(*top_received)
    plt.figure(figsize=(10,6))
    plt.bar(users, counts, color='pink')
    plt.ylabel("Number of Laughs Received (per message)")
    plt.title("Laughs Received per User")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig("plots/laughs/laughs_received.png", dpi=300)
    plt.close()
