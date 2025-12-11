from transformers import pipeline
import torch
import time

emotion_analyzer = pipeline(
    "text-classification",
    model="SamLowe/roberta-base-go_emotions",
    top_k=None,
    device=0
)

while True:
    text = input("Enter a sentence: ")
    if text.strip().lower() == "exit":
        break
    start = time.time()
    result = emotion_analyzer(text)
    top3 = sorted(result[0], key=lambda x: x['score'], reverse=True)[:3]
    end = time.time()
    print("Top 3 emotions:")
    for item in top3:
        print(f"{item['label']} : {round(item['score'], 3)}")
    print("Execution time:", round(end - start, 3), "seconds\n")
