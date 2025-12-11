from openai import OpenAI

client = OpenAI(api_key="REDACTED_API_KEY")


batch_input_file = client.files.create(
    file=open("batch_input.jsonl", "rb"),
    purpose="batch"
)

batch = client.batches.create(
    input_file_id=batch_input_file.id,
    endpoint="/v1/chat/completions",
    completion_window="24h"
)

print("✅ Batch created with ID:", batch.id)
