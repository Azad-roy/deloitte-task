import json
from datetime import datetime

def iso_to_millis(iso_time):
    dt = datetime.fromisoformat(iso_time.replace("Z", "+00:00"))
    return int(dt.timestamp() * 1000)

with open("data-1.json") as f:
    data1 = json.load(f)

with open("data-2.json") as f:
    data2 = json.load(f)

result = []

for item in data1:
    if isinstance(item["timestamp"], str):
        item["timestamp"] = iso_to_millis(item["timestamp"])
    result.append(item)

for item in data2:
    result.append(item)

with open("data-result.json", "w") as f:
    json.dump(result, f, indent=2)

print("Done ✅")