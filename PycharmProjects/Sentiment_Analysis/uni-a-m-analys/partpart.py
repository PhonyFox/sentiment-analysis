import json

INPUT_FILE = "bot_messages.txt"
DONE_FILE = "done.txt"
ERROR_FILE = "error.txt"

with open(INPUT_FILE, "r", encoding="utf-8") as f:
    lines = f.readlines()

last_sent_number = None

done_messages = []
error_messages = []

for line in lines:
    try:
        data = json.loads(line)
        text = data.get("text", "")
        sender_id = data.get("sender_id")

        if sender_id is not None:
            last_sent_number = text.strip()
        elif "✅جستجو موفقیت آمیز بود" in text:
            lines_split = text.splitlines()
            phone_line = next((l for l in lines_split if l.startswith("👤شماره:")), "")
            username_line = next((l for l in lines_split if l.startswith("📌 نام کاربری :")), "")
            phone = phone_line.replace("👤شماره:", "").strip()
            username = username_line.replace("📌 نام کاربری :", "").strip() if "موجود نیست" not in username_line else None

            final_text = phone
            if username:
                final_text += f"\n{username}"
            done_messages.append(final_text)
        elif "لطفا بعد از" in text:
            if last_sent_number:
                error_messages.append(last_sent_number)
            else:
                error_messages.append(text)

    except Exception as e:
        print("Error parsing line:", e)
with open(DONE_FILE, "w", encoding="utf-8") as f:
    for msg in done_messages:
        f.write(msg + "\n\n")
with open(ERROR_FILE, "w", encoding="utf-8") as f:
    for msg in error_messages:
        f.write(msg + "\n\n")

print(f"Saved {len(done_messages)} messages to {DONE_FILE}")
print(f"Saved {len(error_messages)} messages to {ERROR_FILE}")
