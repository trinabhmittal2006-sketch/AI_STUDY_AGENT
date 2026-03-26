import json
import os

MEMORY_FILE = "study_memory.json"

def load_memory():
    if not os.path.exists(MEMORY_FILE):
        return {"progress": [], "scores": []}
    with open(MEMORY_FILE, "r") as f:
        return json.load(f)

def save_memory(data):
    with open(MEMORY_FILE, "w") as f:
        json.dump(data, f, indent=4)

def add_completed_topic(topic):
    data = load_memory()
    data["progress"].append(topic)
    save_memory(data)

def add_score(subject, score):
    data = load_memory()
    data["scores"].append({"subject": subject, "score": score})
    save_memory(data)
