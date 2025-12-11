from transformers import pipeline
from pymongo import MongoClient
import torch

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

messages = list(messages_collection.find({"translation": {"$exists": True, "$ne": ""}}))

all_emotions = {}
sender_emotions = {}
anger_per_sender_percentage = {}
max_angry_percentage = 0
angriest_message = None
most_emotional_message = None
max_total_score = 0

for msg in messages:
    text = msg["translation"]
    result = emotion_analyzer(text)[0]
    total_score = sum(r["score"] for r in result)
    sender = msg.get("sender_id", "unknown")

    if sender not in anger_per_sender_percentage:
        anger_per_sender_percentage[sender] = []

    message_anger = 0
    for r in result:
        label = r["label"]
        score = r["score"]
        all_emotions[label] = all_emotions.get(label, 0) + score
        if sender not in sender_emotions:
            sender_emotions[sender] = {}
        sender_emotions[sender][label] = sender_emotions[sender].get(label, 0) + score
        if label.lower() == "anger":
            message_anger = score / total_score * 100  # درصد خشم در پیام
            anger_per_sender_percentage[sender].append(message_anger)
            if message_anger > max_angry_percentage:
                max_angry_percentage = message_anger
                angriest_message = msg
    if total_score > max_total_score:
        max_total_score = total_score
        most_emotional_message = msg

print("Percentage of anger per sender in each message:")
for sender, percentages in anger_per_sender_percentage.items():
    avg_percentage = sum(percentages) / len(percentages)
    print(f"Sender {sender}: messages count={len(percentages)}, average anger={round(avg_percentage, 2)}%")

if angriest_message:
    print("\nMost angry message (highest anger %):")
    print(f"ID: {angriest_message['id']}")
    print(f"Sender: {angriest_message['sender_id']}")
    print(f"Text: {angriest_message['translation']}")
    print(f"Anger %: {round(max_angry_percentage, 2)}%")
