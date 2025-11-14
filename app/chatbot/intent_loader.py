import json

def load_intents(path="/home/dark-side/Inovaqo-tasks/Chatbot-2025-11-13/legal_advisor_bot/intent.json"):
    with open(path, "r") as f:
        data = json.load(f)
    return data.get("intents", [])
