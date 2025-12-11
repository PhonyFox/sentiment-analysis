from pymongo import MongoClient
from datetime import datetime

mongo_client = MongoClient("mongodb://localhost:27017/")
db = mongo_client["telegram_db"]
messages_collection = db["messages"]

all_messages = messages_collection.find().sort("date", -1)

count = 0
for idx, msg in enumerate(all_messages, 1):
    count += 1
    print(f"📌 Message #{idx}")
    print(f"ID               : {msg.get('id', '-')}")
    print(f"Sender ID        : {msg.get('sender_id', '-')}")
    print(f"From ID          : {msg.get('from_id', '-')}")
    print(f"Peer ID          : {msg.get('peer_id', '-')}")
    text = msg.get('text') or "-"
    print(f"Text             : {text}")
    message_content = msg.get('message') or "-"
    print(f"Message          : {message_content}")
    date = msg.get('date')
    date_str = datetime.strftime(date, "%Y-%m-%d %H:%M:%S") if date else "-"
    print(f"Date             : {date_str}")
    print(f"Media            : {msg.get('media', '-')}")
    print(f"Reply to Msg ID  : {msg.get('reply_to_msg_id', '-')}")
    print(f"Reply to Text    : {msg.get('reply_to_text', '-')}")
    print(f"Entities         : {msg.get('entities', '-')}")
    print(f"Views            : {msg.get('views', '-')}")
    print(f"Forwards         : {msg.get('forwards', '-')}")
    edit_date = msg.get('edit_date')
    edit_date_str = datetime.strftime(edit_date, "%Y-%m-%d %H:%M:%S") if edit_date else "-"
    print(f"Edit Date        : {edit_date_str}")
    print(f"Forward          : {msg.get('forward', '-')}")
    print(f"Buttons          : {msg.get('buttons', '-')}")
    print(f"Web Preview      : {msg.get('web_preview', '-')}")

    emotions = msg.get("emotions", [])
    if emotions:
        top3 = sorted(emotions, key=lambda x: x['score'], reverse=True)[:3]
        print("Top Emotions     : " + ", ".join(f"{item['label']}:{round(item['score'], 3)}" for item in top3))
    else:
        print("Top Emotions     : -")

    print("=" * 80)
    if count >= 5000:
        break
