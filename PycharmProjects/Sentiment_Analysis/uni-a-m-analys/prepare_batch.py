import json

input_file = "text_messages.txt"
output_file = "batch_input.jsonl"

with open(input_file, "r", encoding="utf-8") as f_in, open(output_file, "w", encoding="utf-8") as f_out:
    for line in f_in:
        line = line.strip()
        if not line:
            continue
        try:
            msg_id, text = line.split("→", 1)
            msg_id = msg_id.strip()
            text = text.strip()

            task = {
                "custom_id": msg_id,
                "method": "POST",
                "url": "/v1/chat/completions",
                "body": {
                    "model": "gpt-5-nano",
                    "messages": [
                        {
                            "role": "user",
                            "content": f"Translate this Persian text to English only, no comments:\n\n{text}"
                        }
                    ]
                }
            }
            f_out.write(json.dumps(task, ensure_ascii=False) + "\n")
        except ValueError:
            continue

print(f" {output_file} is ready")
