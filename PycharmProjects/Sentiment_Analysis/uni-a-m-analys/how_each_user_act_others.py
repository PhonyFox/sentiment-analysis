import json
from collections import defaultdict
import matplotlib.pyplot as plt
import seaborn as sns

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

user_reply_emotions = defaultdict(lambda: defaultdict(list))

for msg in messages:
    sender = msg.get("sender_id")
    if sender not in user_mapping:
        continue
    if msg.get("reply_to_msg_id"):
        for e in msg.get("emotions", []):
            label = e["label"]
            perc = e["score"]
            if label.lower() == "neutral":
                continue
            user_reply_emotions[sender][label].append(perc)

for user_id, emotions in user_reply_emotions.items():
    labels = []
    values = []
    for label, scores in emotions.items():
        avg = sum(scores)/len(scores)
        if avg >= 2:
            labels.append(label)
            values.append(avg)
    if not labels:
        continue
    total = sum(values)
    values = [v/total*100 for v in values]
    plt.figure(figsize=(6,6))
    plt.pie(values, labels=labels, autopct="%1.1f%%", colors=sns.color_palette("colorblind", n_colors=len(labels)))
    plt.title(f"Reply Emotions of {user_mapping[user_id]}")
    plt.tight_layout()
    plt.show()
