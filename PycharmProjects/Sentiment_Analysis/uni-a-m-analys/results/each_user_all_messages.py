import json
from collections import defaultdict
import matplotlib.pyplot as plt
import seaborn as sns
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

with open("messages_emotions.json", "r", encoding="utf-8") as f:
    messages = json.load(f)

exclude_labels = {"neutral", "amusement", "approval", "disapproval"}

user_all_emotions = defaultdict(lambda: defaultdict(list))

for msg in messages:
    sender = msg.get("sender_id")
    if sender not in user_mapping:
        continue
    for e in msg.get("emotions", []):
        label = e["label"].lower()
        perc = e["score"]
        if label in exclude_labels:
            continue
        user_all_emotions[sender][label].append(perc)

all_labels = set()
for emotions in user_all_emotions.values():
    all_labels.update(emotions.keys())

label_max_values = {}
for label in all_labels:
    max_val = 0
    for emotions in user_all_emotions.values():
        if label in emotions:
            avg = sum(emotions[label]) / len(emotions[label])
            if avg > max_val:
                max_val = avg
    label_max_values[label] = max_val

filtered_labels = {label for label, max_val in label_max_values.items() if max_val >= 2}

for user_id, emotions in user_all_emotions.items():
    labels = []
    values = []
    for label in filtered_labels:
        if label in emotions:
            avg = sum(emotions[label]) / len(emotions[label])
            scaled = avg / label_max_values[label] * 100
            if scaled >= 2:
                labels.append(label)
                values.append(scaled)
    if not labels:
        continue
    plt.figure(figsize=(6, 6))
    plt.pie(values, labels=labels, autopct="%1.1f%%", colors=sns.color_palette("colorblind", n_colors=len(labels)))
    plt.title(f"All Sent Emotions of {user_mapping[user_id]}")
    plt.tight_layout()

    folder_path = os.path.join("plots", "one_by_one", user_mapping[user_id])
    os.makedirs(folder_path, exist_ok=True)
    file_path = os.path.join(folder_path, "all_sent_emotions.png")
    plt.savefig(file_path, dpi=300)
    plt.close()
