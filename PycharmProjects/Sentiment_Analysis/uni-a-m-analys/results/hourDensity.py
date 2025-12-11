from pymongo import MongoClient
from collections import Counter
import matplotlib.pyplot as plt
import os

mongo_client = MongoClient("mongodb://localhost:27017/")
db = mongo_client["telegram_db"]
messages_collection = db["messages"]

hours = []

for msg in messages_collection.find():
    timestamp = msg.get("date")
    if timestamp:
        if hasattr(timestamp, "hour"):
            hours.append(timestamp.hour)
        else:
            try:
                hours.append(int(timestamp.split("T")[1].split(":")[0]))
            except:
                continue

hour_counts = Counter(hours)
most_common_hour, count = hour_counts.most_common(1)[0]
print(f"Most active hour: {most_common_hour}:00 - {most_common_hour}:59 with {count} messages")

hours_list = list(range(24))
counts_list = [hour_counts.get(h, 0) for h in hours_list]

plt.figure(figsize=(12,6))
plt.bar(hours_list, counts_list, color='skyblue')
plt.xticks(hours_list)
plt.xlabel("Hour of Day")
plt.ylabel("Number of Messages")
plt.title("Messages per Hour")
plt.tight_layout()

os.makedirs("plots/hourly_activity", exist_ok=True)
plt.savefig("plots/hourly_activity/messages_per_hour.png", dpi=300)
plt.close()
