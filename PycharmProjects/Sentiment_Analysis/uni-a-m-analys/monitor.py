import time

from openai import OpenAI
client = OpenAI(api_key="REDACTED_API_KEY")

while True:
    batch = client.batches.retrieve("batch_68bb0574c90081908e88973e7c0d5c05")
    sign = "❌" if batch.status == "in_progress" else "✅"
    print(batch, sign)
    time.sleep(10)
# C:\Users\Afra\AppData\Local\Programs\Python\Python312\python.exe C:\Users\Afra\PycharmProjects\Sentiment_Analysis\uni-a-m-analys\send_split.py
# Sending batch 1 to OpenAI...
# Batch created with ID: batch_68bb0574c90081908e88973e7c0d5c05
# Sending batch 2 to OpenAI...
# Batch created with ID: batch_68bb05ade6c88190a25c050b0ed70626
# Sending batch 3 to OpenAI...
# Batch created with ID: batch_68bb05e7b564819081bea4aa196868b5
# Sending batch 4 to OpenAI...
# Batch created with ID: batch_68bb0629d624819095a5227cc8a2f46b
# Sending batch 5 to OpenAI...
# Batch created with ID: batch_68bb06521fec8190bc5c51cd3bf4a4c1
