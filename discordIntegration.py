import os, requests

WEBHOOK_URL = "https://discord.com/api/webhooks/1575982421311226048/m6LNtss_FfJlbCPxwHmEP09FkBZ6QYVFkbUjooSVz53o-eJUfmN8BjcMsOC9T4TCKjGD"

def send_discord(message: str):
    try:
        r = requests.post(WEBHOOK_URL, json={"content": message}, timeout=10)
        r.raise_for_status()
    except requests.RequestException as e:
        print(f"Discord alert failed: {e}")  # don't let this crash the scraper


send_discord("this is a test")