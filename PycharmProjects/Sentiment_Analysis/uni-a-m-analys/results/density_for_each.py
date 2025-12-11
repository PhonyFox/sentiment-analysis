from pymongo import MongoClient
from datetime import timedelta
import matplotlib.pyplot as plt
import os

mongo_client = MongoClient("mongodb://localhost:27017/")
db = mongo_client["telegram_db"]
messages_collection = db["messages"]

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

output_folder = "plots/message_density_per_user"
os.makedirs(output_folder, exist_ok=True)

for user_id, user_name in user_mapping.items():
    user_messages = [msg['date'] for msg in messages_collection.find({"sender_id": user_id}) if msg.get('date')]
    if not user_messages:
        continue
    user_messages.sort()
    n = len(user_messages)
    start = 0
    counts = []
    for end in range(n):
        while user_messages[end] - user_messages[start] > timedelta(days=2):
            start += 1
        count = end - start + 1
        counts.append((user_messages[end], count))
    if counts:
        dates, msg_counts = zip(*counts)
        plt.figure(figsize=(14,6))
        plt.plot(dates, msg_counts, color='purple', linewidth=1.5)
        plt.xlabel("Date")
        plt.ylabel("Number of Messages in 2-Day Window")
        plt.title(f"Message Density Over Time: {user_name}")
        plt.tight_layout()
        plt.savefig(f"{output_folder}/{user_name}_message_density.png", dpi=300)
        plt.close()
