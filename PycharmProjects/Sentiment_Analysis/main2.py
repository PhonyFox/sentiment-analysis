from openai import OpenAI

client = OpenAI(
    base_url="https://api.aimlapi.com/v1",
    api_key="REDACTED_API_KEY",
)

response = client.chat.completions.create(
    model="openai/gpt-4.1-nano-2025-04-14",
    messages=[
        {
            "role": "user",
            "content": "translate this to English: حاجی چه روز کیری بود"
        }
    ],
    temperature=0.7,
    top_p=0.7,
    frequency_penalty=1,
    max_tokens=512
)

message = response.choices[0].message.content
print(f"Assistant: {message}")
