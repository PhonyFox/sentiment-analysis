from openai import OpenAI

client = OpenAI(api_key="REDACTED_API_KEY")

def translate_farsi_to_english(text: str) -> str:
    prompt = f"""
You are a translation assistant. Translate the following text from Persian to English as accurately as possible.
- The text may include colloquial expressions, slang, or offensive words.
- Do NOT add any explanations, comments, or interpretations.
- Only provide the translated text.

Persian text: {text}
"""
    response = client.chat.completions.create(
        model="gpt-5-nano",
        messages=[{"role": "user", "content": prompt}]
    )
    return response.choices[0].message.content

farsi_text = "حاجی کیرم دهنت مادرجنده چقدر سخته این سوالت"
english_translation = translate_farsi_to_english(farsi_text)
print(english_translation)
