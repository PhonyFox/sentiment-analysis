from openai import OpenAI
import os

client = OpenAI(api_key="REDACTED_API_KEY")


def send_batch_to_openai(batch_file_path):
    with open(batch_file_path, "rb") as batch_file:
        batch_input_file = client.files.create(file=batch_file, purpose="batch")

        batch = client.batches.create(
            input_file_id=batch_input_file.id,
            endpoint="/v1/chat/completions",
            completion_window="24h"
        )

        print(f"Batch created with ID: {batch.id}")


def process_batches(batch_file_prefix):
    for i in range(1, 6):
        batch_file_path = f"{batch_file_prefix}_batch_{i}.jsonl"
        if os.path.exists(batch_file_path):
            print(f"Sending batch {i} to OpenAI...")
            send_batch_to_openai(batch_file_path)
        else:
            print(f"Batch file {batch_file_path} not found.")


process_batches("batch_input")
