from pymongo import MongoClient

mongo_client = MongoClient("mongodb://localhost:27017/")
db = mongo_client["telegram_db"]
messages_collection = db["messages"]

messages_with_anger = []
for msg in messages_collection.find({"emotions": {"$exists": True}}):
    anger_score = 0.0
    for e in msg["emotions"]:
        if e["label"].lower() == "anger":
            anger_score = e["score"]
            break
    messages_with_anger.append((anger_score, msg))

messages_with_anger.sort(key=lambda x: x[0], reverse=True)

for score, msg in messages_with_anger[:10]:
    print(f"🔥 Anger: {round(score, 3)}")
    print(f"Text: {msg.get('text')}")
    print("-" * 50)
