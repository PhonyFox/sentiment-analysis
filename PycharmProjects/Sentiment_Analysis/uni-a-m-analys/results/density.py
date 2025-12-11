from pymongo import MongoClient
from datetime import timedelta
import matplotlib.pyplot as plt
import os

mongo_client = MongoClient("mongodb://localhost:27017/")
db = mongo_client["telegram_db"]
messages_collection = db["messages"]

all_messages = [msg for msg in messages_collection.find() if msg.get('date')]
all_messages.sort(key=lambda x: x['date'])
all_dates = [msg['date'] for msg in all_messages]

max_count = 0
best_start, best_end = None, None
start = 0
n = len(all_dates)
counts = []

for end in range(n):
    while all_dates[end] - all_dates[start] > timedelta(days=2):
        start += 1
    count = end - start + 1
    counts.append((all_dates[end], count))
    if count > max_count:
        max_count = count
        best_start, best_end = all_dates[start], all_dates[end]

print(f"Maximum density: {max_count} messages between {best_start} and {best_end}")

dates, msg_counts = zip(*counts)
plt.figure(figsize=(14,6))
plt.plot(dates, msg_counts, color='purple')
plt.xlabel("Date")
plt.ylabel("Number of Messages in 2-Day Window")
plt.title("Message Density Over Time")
plt.tight_layout()

os.makedirs("plots", exist_ok=True)
plt.savefig("plots/message_density_over_time.png", dpi=300)
plt.close()
