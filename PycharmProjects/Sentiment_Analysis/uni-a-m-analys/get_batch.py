from openai import OpenAI

client = OpenAI(api_key="REDACTED_API_KEY")

batch_id = "batch_68bb0574c90081908e88973e7c0d5c05"

batch_status = client.batches.retrieve(batch_id)

if batch_status.output_file_id:
    output_file = client.files.download(batch_status.output_file_id)
    with open("translated_messages.jsonl", "wb") as f:
        for chunk in output_file.iter_bytes():
            f.write(chunk)
else:
    print("Output file not ready yet.")
