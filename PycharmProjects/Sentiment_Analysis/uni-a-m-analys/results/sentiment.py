import json
from collections import defaultdict
import matplotlib.pyplot as plt
import os

with open("messages_emotions.json", "r", encoding="utf-8") as f:
    messages = json.load(f)

exclude_labels = {"neutral"}

emotion_sums = defaultdict(float)
count_messages = 0

for msg in messages:
    emotions = msg.get("emotions", [])
    if not emotions:
        continue
    for e in emotions:
        label = e["label"].lower()
        score = e["score"] * 100  # scale to 100
        if label in exclude_labels:
            continue
        emotion_sums[label] += score
    count_messages += 1

emotion_avg = {k: round(v / count_messages, 2) for k, v in emotion_sums.items()}

print("📊 Average emotion scores (scaled to 100, neutral removed):")
for label, avg_score in emotion_avg.items():
    print(f"{label}: {avg_score}")

# ساخت پوشه plots اگر وجود نداشت
os.makedirs("plots", exist_ok=True)

plt.figure(figsize=(12, 6))
plt.bar(emotion_avg.keys(), emotion_avg.values(), color="purple")
plt.xticks(rotation=90)
plt.ylabel("Average Score (scaled to 100)")
plt.title("Average Emotion Scores (from messages_emotions.json)")
plt.tight_layout()

# ذخیره نمودار
output_path = os.path.join("plots", "average_emotions.png")
plt.savefig(output_path, dpi=300)

print(f"✅ Chart saved as {output_path}")
