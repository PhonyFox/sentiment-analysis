model_name = "HooshvareLab/bert-fa-base-uncased-sentiment-deepsentipers-multi"
tokenizer = AutoTokenizer.from_pretrained(model_name)
model = AutoModelForSequenceClassification.from_pretrained(model_name)

sentiment_pipe = pipeline("sentiment-analysis", model=model, tokenizer=tokenizer)

print(sentiment_pipe("امروز خیلی خوشحال بودم 😍"))
print(sentiment_pipe("این خبر منو عصبانی کرد 😡"))
print(sentiment_pipe("هیچ حسی نداشتم 🤷"))
