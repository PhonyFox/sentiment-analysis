import json
from collections import defaultdict
from datetime import datetime
import matplotlib.pyplot as plt
import matplotlib.cm as cm
import os

with open("messages_emotions.json", "r", encoding="utf-8") as f:
    messages = json.load(f)

hourly_emotions = defaultdict(lambda: defaultdict(list))

for msg in messages:
    timestamp = msg.get("date")
    if not timestamp:
        continue
    try:
        dt = datetime.fromisoformat(timestamp)
    except ValueError:
        continue
    hour = dt.hour
    for e in msg.get("emotions", []):
        label = e["label"]
        perc = e["score"]
        if label.lower() == "neutral":
            continue
        hourly_emotions[hour][label].append(perc)

hours = list(range(24))
top_n = 3

hourly_top_emotions = defaultdict(dict)
all_labels = set()

for h in hours:
    emotions = hourly_emotions.get(h, {})
    avg_emotions = {label: sum(vals)/len(vals) for label, vals in emotions.items() if vals}
    top_emotions = dict(sorted(avg_emotions.items(), key=lambda x: x[1], reverse=True)[:top_n])
    hourly_top_emotions[h] = top_emotions
    all_labels.update(top_emotions.keys())

all_labels = sorted(all_labels)
n_colors = len(all_labels)
cmap = cm.get_cmap('tab20', n_colors)
palette = [cmap(i) for i in range(n_colors)]

plt.figure(figsize=(18,6))
bottom = [0]*24
for idx, label in enumerate(all_labels):
    values = [hourly_top_emotions[h].get(label, 0) for h in hours]
    total_per_hour = [sum([hourly_top_emotions[h].get(l,0) for l in all_labels]) for h in hours]
    values_normalized = [v/t if t>0 else 0 for v,t in zip(values,total_per_hour)]
    plt.bar(hours, values_normalized, bottom=bottom, color=palette[idx], label=label)
    bottom = [b+v for b,v in zip(bottom, values_normalized)]

plt.xticks(hours)
plt.xlabel("Hour of Day")
plt.ylabel("Normalized Emotion %")
plt.title(f"Top {top_n} Emotions per Hour (excluding Neutral, normalized)")
plt.legend(title="Emotion", bbox_to_anchor=(0.5,-0.25), loc='upper center', ncol=(len(all_labels)+1)//2, labelspacing=0.2)
plt.tight_layout()

os.makedirs("plots/hourly_emotions", exist_ok=True)
plt.savefig("plots/hourly_emotions/top_emotions_per_hour.png", dpi=300)
plt.close()
