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

user_hours = {uid: [] for uid in user_mapping}

for msg in messages_collection.find():
    sender_id = msg.get("sender_id")
    if sender_id not in user_mapping:
        continue
    timestamp = msg.get("date")
    if not timestamp:
        continue
    hour = None
    if hasattr(timestamp, "hour"):
        hour = timestamp.hour
    else:
        try:
            hour = int(timestamp.split("T")[1].split(":")[0])
        except:
            continue
    if hour is not None:
        user_hours[sender_id].append(hour)

os.makedirs("plots/hourly_activity_per_user", exist_ok=True)

for uid, hours in user_hours.items():
    if not hours:
        continue
    hour_counts = Counter(hours)
    most_common_hour, count = hour_counts.most_common(1)[0]
    print(f"{user_mapping[uid]} most active hour: {most_common_hour}:00 - {most_common_hour}:59 with {count} messages")

    hours_list = list(range(24))
    counts_list = [hour_counts.get(h, 0) for h in hours_list]

    plt.figure(figsize=(12,6))
    plt.bar(hours_list, counts_list, color='skyblue')
    plt.xticks(hours_list)
    plt.xlabel("Hour of Day")
    plt.ylabel("Number of Messages")
    plt.title(f"Messages per Hour for {user_mapping[uid]}")
    plt.tight_layout()
    plt.savefig(f"plots/hourly_activity_per_user/{user_mapping[uid]}_messages_per_hour.png", dpi=300)
    plt.close()
