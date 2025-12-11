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

exclude_labels = {"neutral"}

with open("messages_emotions.json", "r", encoding="utf-8") as f:
    messages = json.load(f)

msg_dict = {msg['id']: msg for msg in messages}
pair_emotions = defaultdict(lambda: defaultdict(list))

for msg in messages:
    sender = msg.get("sender_id")
    reply_to_id = msg.get("reply_to_msg_id")
    if not sender or not reply_to_id:
        continue
    receiver_msg = msg_dict.get(reply_to_id)
    if not receiver_msg:
        continue
    receiver = receiver_msg.get("sender_id")
    if sender not in user_mapping or receiver not in user_mapping:
        continue
    for e in msg.get("emotions", []):
        label = e["label"].lower()
        perc = e["score"]
        if label in exclude_labels:
            continue
        pair_emotions[(sender, receiver)][label].append(perc)

all_labels = set()
for emotions in pair_emotions.values():
    all_labels.update(emotions.keys())

label_max_values = {}
for label in all_labels:
    max_val = 0
    for emotions in pair_emotions.values():
        if label in emotions:
            avg = sum(emotions[label]) / len(emotions[label])
            if avg > max_val:
                max_val = avg
    label_max_values[label] = max_val

filtered_labels = {label for label, max_val in label_max_values.items() if max_val >= 2}

base_dir = "plots/one_by_one"
os.makedirs(base_dir, exist_ok=True)

for (sender, receiver), emotions in pair_emotions.items():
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
    top_labels_values = sorted(zip(values, labels), reverse=True)[:10]
    values, labels = zip(*top_labels_values)
    plt.figure(figsize=(6, 6))
    plt.pie(values, labels=labels, autopct="%1.1f%%", colors=sns.color_palette("colorblind", n_colors=len(labels)))
    plt.title(f"{user_mapping[sender]} → {user_mapping[receiver]}")
    plt.tight_layout()

    sender_dir = os.path.join(base_dir, user_mapping[sender])
    os.makedirs(sender_dir, exist_ok=True)
    filename = f"{user_mapping[sender]}_to_{user_mapping[receiver]}.png"
    plt.savefig(os.path.join(sender_dir, filename), dpi=300)
    plt.close()
