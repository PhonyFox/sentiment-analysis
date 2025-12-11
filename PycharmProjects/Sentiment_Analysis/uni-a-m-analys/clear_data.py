from transformers import pipeline
from pymongo import MongoClient
import torch
from collections import defaultdict
import json
from bson import ObjectId
from datetime import datetime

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

def make_json_serializable(msg):
    new_msg = {}
    for k, v in msg.items():
        if isinstance(v, ObjectId):
            new_msg[k] = str(v)
        elif isinstance(v, datetime):
            new_msg[k] = v.isoformat()
        else:
            new_msg[k] = v
    return new_msg

messages = list(messages_collection.find({"translation": {"$exists": True, "$ne": ""}}))
processed_messages = []

for msg in messages:
    sender = msg.get("sender_id")
    if sender not in user_mapping:
        continue
    text = msg["translation"]
    result = emotion_analyzer(text)[0]
    total_score = sum(r["score"] for r in result) or 1
    emotions = []
    for r in result:
        label = r["label"]
        perc = r["score"] / total_score * 100
        emotions.append({"label": label, "score": perc})
    msg_copy = make_json_serializable(msg)
    msg_copy["emotions"] = emotions
    processed_messages.append(msg_copy)

with open("messages_emotions.json", "w", encoding="utf-8") as f:
    json.dump(processed_messages, f, ensure_ascii=False, indent=2)

print(f"Processed {len(processed_messages)} messages and saved to messages_emotions.json")
