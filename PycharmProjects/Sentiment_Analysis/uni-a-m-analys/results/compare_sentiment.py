import json
from collections import defaultdict
import matplotlib.pyplot as plt
import seaborn as sns
import os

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

with open("messages_emotions.json", "r", encoding="utf-8") as f:
    messages = json.load(f)

user_sent_emotions = defaultdict(lambda: defaultdict(list))

for msg in messages:
    sender = msg.get("sender_id")
    if sender not in user_mapping:
        continue
    for e in msg.get("emotions", []):
        label = e["label"]
        perc = e["score"]
        user_sent_emotions[sender][label].append(perc)

labels = list(user_sent_emotions.keys())
all_emotions = list(next(iter(user_sent_emotions.values())).keys())
colors = sns.color_palette("colorblind", n_colors=len(labels))

output_folder = "plots/average_sent_emotions"
os.makedirs(output_folder, exist_ok=True)

for e in all_emotions:
    averages = [average(user_sent_emotions[s][e]) for s in labels]
    max_val = max(averages)
    plt.figure(figsize=(10,5))
    plt.bar([user_mapping[s] for s in labels], averages, color=colors)
    plt.ylabel(f"Average {e} %")
    plt.title(f"Comparison of {e} Emotion Across Users")
    plt.ylim(0, max(max_val*1.2, 5))
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig(f"{output_folder}/{e.replace(' ','_')}_comparison.png", dpi=300)
    plt.close()
