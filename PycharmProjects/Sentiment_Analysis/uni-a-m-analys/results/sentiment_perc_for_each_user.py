from transformers import pipeline
from pymongo import MongoClient
import torch
from collections import defaultdict
import matplotlib.pyplot as plt
import seaborn as sns
import os

device = 0 if torch.cuda.is_available() else -1

emotion_analyzer = pipeline(
    "text-classification",
    model="SamLowe/roberta-base-go_emotions",
    top_k=None,
    device=device
)

mongo_client = MongoClient("mongodb://localhost:27017/")
db = mongo_client["telegram_db"]
messages_collection = db["messages"]

def average(lst):
    return sum(lst)/len(lst) if lst else 0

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

user_sent_emotions = defaultdict(lambda: defaultdict(list))

messages = list(messages_collection.find({"translation": {"$exists": True, "$ne": ""}}))

for msg in messages:
    sender = msg.get("sender_id")
    if sender not in user_mapping:
        continue
    text = msg["translation"]
    result = emotion_analyzer(text)[0]
    total_score = sum(r["score"] for r in result) or 1
    for r in result:
        label = r["label"]
        if label.lower() == "neutral":
            continue
        perc = r["score"] / total_score * 100
        user_sent_emotions[sender][label].append(perc)

labels = list(user_sent_emotions.keys())
emotions = list(next(iter(user_sent_emotions.values())).keys())
data = {e: [average(user_sent_emotions[s][e]) for s in labels] for e in emotions}

x = range(len(labels))
bottom = [0]*len(labels)
plt.figure(figsize=(12,6))
colors = sns.color_palette("colorblind", n_colors=len(emotions))
for idx, e in enumerate(emotions):
    plt.bar(x, data[e], label=e, bottom=bottom, color=colors[idx])
    bottom = [bottom[i]+data[e][i] for i in range(len(labels))]

plt.xticks(x, [user_mapping[s] for s in labels], rotation=45)
plt.ylabel("Average emotion %")
plt.title("Average emotions per sender (Neutral excluded)")
plt.legend(loc='upper center', bbox_to_anchor=(0.5, -0.15), ncol=4)
plt.tight_layout()

# 📂 ذخیره‌سازی با کیفیت بالا
output_dir = "plots"
os.makedirs(output_dir, exist_ok=True)
output_path = os.path.join(output_dir, "average_emotions_per_sender.png")
plt.savefig(output_path, dpi=300, bbox_inches="tight")
plt.close()

print(f"✅ نمودار با موفقیت در '{output_path}' ذخیره شد.")
