import json
from ollama import chat

with open("data/cases.json") as file:
    cases = json.load(file)

for case in cases:
    print(f"\n--- {case['name']} ---")

    prompt = f"""List the tasks in the meeting notes. For each task give the title, owner and deadline.

Notes:
{case["notes"]}"""

    reply = chat(model="llama3.2", messages=[{"role": "user", "content": prompt}])
    print(reply.message.content)