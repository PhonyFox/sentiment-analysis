import json


def split_file(input_file_path, output_file_prefix, max_requests_per_batch=50000):
    with open(input_file_path, "r", encoding="utf-8") as file:
        lines = file.readlines()

    num_batches = len(lines) // max_requests_per_batch + 1

    for i in range(num_batches):
        batch_lines = lines[i * max_requests_per_batch: (i + 1) * max_requests_per_batch]
        output_file_path = f"{output_file_prefix}_batch_{i + 1}.jsonl"

        with open(output_file_path, "w", encoding="utf-8") as output_file:
            output_file.writelines(batch_lines)

        print(f"Created batch file: {output_file_path}")



split_file("batch_input.jsonl", "batch_input")
