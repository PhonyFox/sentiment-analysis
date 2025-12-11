INPUT_FILE = "done.txt"
OUTPUT_FILE = "usernames.txt"

usernames = []

with open(INPUT_FILE, "r", encoding="utf-8") as f:
    lines = f.readlines()

for line in lines:
    line = line.strip()
    if line and not line[0].isdigit():
        usernames.append("@" + line)

with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
    for u in usernames:
        f.write(u + "\n")

print(f"Extracted {len(usernames)} usernames with @ to {OUTPUT_FILE}")
