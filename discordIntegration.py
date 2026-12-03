import requests
import os
from dotenv import load_dotenv

load_dotenv()

WEBHOOK_URL = os.getenv("WEBHOOK_URL")

def sendDiscord(message: str):
    try:
        r = requests.post(WEBHOOK_URL, json={"content": message}, timeout=10)
        r.raise_for_status()
    except requests.RequestException as e:
        print(f"Discord alert failed: {e}")  # don't let this crash the scraper


sendDiscord("test")