import requests
from backend.config import api_key

URL = "https://api.mistral.ai/v1/chat/completions"

def chat_mistral(messages):
    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json"
    }

    payload = {
        "model": "mistral-medium",
        "messages": messages,
        "temperature": 0.7
    }

    res = requests.post(URL, headers=headers, json=payload)
    return res.json()["choices"][0]["message"]["content"]