from pymongo import MongoClient
from collections import Counter, defaultdict
import matplotlib.pyplot as plt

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

total_messages_by_user = Counter()
for msg in all_messages:
    sender_id = msg.get("sender_id")
    if sender_id in user_mapping:
        total_messages_by_user[sender_id] += 1

reply_counter = Counter()
for msg in all_messages:
    reply_to = msg.get("reply_to_msg_id")
    if reply_to:
        sender_id = id_to_sender.get(reply_to)
        if sender_id in user_mapping:
            reply_counter[sender_id] += 1

top_replies = [(user_mapping[uid], count / total_messages_by_user[uid] * 100 if total_messages_by_user[uid] else 0) for uid, count in reply_counter.items()]
top_replies.sort(key=lambda x: x[1], reverse=True)
if top_replies:
    users, ratios = zip(*top_replies)
    plt.figure(figsize=(10,6))
    plt.bar(users, ratios, color='skyblue')
    plt.ylabel("Percentage of Replies Received")
    plt.title("Replies Received per User (%)")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()

emoji_list = "😂🤣😊😍😢😡😱❤️👍🎉😎🤔🙄😭😜😇😏😉😅😁😋😤🤩😬🤪😪🤤🥳🤯🫣🫠"
emoji_sent = {name: Counter() for name in user_mapping.values()}
emoji_received = {name: Counter() for name in user_mapping.values()}

for msg in all_messages:
    text = msg.get("text") or msg.get("message") or ""
    sender_id = msg.get("sender_id")
    if sender_id in user_mapping:
        sender_name = user_mapping[sender_id]
        emojis_in_text = [c for c in text if c in emoji_list]
        emoji_sent[sender_name].update(emojis_in_text)
        reply_to = msg.get("reply_to_msg_id")
        if reply_to:
            original_sender = id_to_sender.get(reply_to)
            if original_sender in user_mapping:
                receiver_name = user_mapping[original_sender]
                emoji_received[receiver_name].update(emojis_in_text)

for user in user_mapping.values():
    total_sent_msgs = total_messages_by_user.get(list(user_mapping.keys())[list(user_mapping.values()).index(user)],1)
    top_sent = [(e, count/total_sent_msgs*100) for e, count in emoji_sent[user].most_common(5)]
    top_received = [(e, count/total_sent_msgs*100) for e, count in emoji_received[user].most_common(5)]
    print(f"\nTop emojis sent by {user}: {top_sent}")
    print(f"Top emojis received by {user}: {top_received}")

laugh_counter_sent = Counter()
laugh_counter_received = Counter()
for msg in all_messages:
    text = msg.get("text") or msg.get("message") or ""
    sender_id = msg.get("sender_id")
    if sender_id in user_mapping and "😂" in text:
        laugh_counter_sent[sender_id] += text.count("😂")
    reply_to = msg.get("reply_to_msg_id")
    if reply_to:
        original_sender = id_to_sender.get(reply_to)
        if original_sender in user_mapping and "😂" in text:
            laugh_counter_received[original_sender] += text.count("😂")

top_sent = [(user_mapping[uid], count/total_messages_by_user[uid]*100 if total_messages_by_user[uid] else 0) for uid, count in laugh_counter_sent.items()]
top_sent.sort(key=lambda x: x[1], reverse=True)
if top_sent:
    users, ratios = zip(*top_sent)
    plt.figure(figsize=(10,6))
    plt.bar(users, ratios, color='orange')
    plt.ylabel("Percentage of Laughs Sent")
    plt.title("Laughs Sent per User (%)")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()

top_received = [(user_mapping[uid], count/total_messages_by_user[uid]*100 if total_messages_by_user[uid] else 0) for uid, count in laugh_counter_received.items()]
top_received.sort(key=lambda x: x[1], reverse=True)
if top_received:
    users, ratios = zip(*top_received)
    plt.figure(figsize=(10,6))
    plt.bar(users, ratios, color='pink')
    plt.ylabel("Percentage of Laughs Received")
    plt.title("Laughs Received per User (%)")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()
