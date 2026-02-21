# ai_client.py
import requests
from config import OLLAMA_URL, OLLAMA_MODEL

def ask_local_ai(prompt):
    try:
        payload = {
            "model": OLLAMA_MODEL,
            "prompt": prompt,
            "stream": False
        }
        res = requests.post(OLLAMA_URL, json=payload, timeout=60)
        if res.status_code == 200:
            data = res.json()
            return data.get("response", "No response from AI.")
        else:
            return "Local AI error."
    except Exception as e:
        return f"AI not available: {e}"