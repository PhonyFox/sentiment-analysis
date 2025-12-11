from transformers import AutoTokenizer, AutoModelForSequenceClassification, pipeline
import torch
import time

MODEL_NAME = "HooshvareLab/bert-base-parsbert-uncased"

tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME)
model = AutoModelForSequenceClassification.from_pretrained(MODEL_NAME, num_labels=2)

emotion_analyzer = pipeline(
    "text-classification",
    model=model,
    tokenizer=tokenizer,
    top_k=None,
    device=0 if torch.cuda.is_available() else -1
)

while True:
    text = input("متن فارسی خود را وارد کنید: ")
    if text.strip().lower() == "exit":
        break
    start = time.time()
    result = emotion_analyzer(text)
    top3 = sorted(result[0], key=lambda x: x['score'], reverse=True)[:3]
    end = time.time()
    print("Top 3 احساسات:")
    for item in top3:
        print(f"{item['label']} : {round(item['score'], 3)}")
    print("زمان اجرا:", round(end - start, 3), "ثانیه\n")
