import requests
from config import PUSHOVER_TOKEN, PUSHOVER_USER

def push(message):
    response = requests.post(
        "https://api.pushover.net/1/messages.json",
        data={
            "token": PUSHOVER_TOKEN,
            "user": PUSHOVER_USER,
            "message": message
        }
    )
    if response.status_code != 200:
        print(f"Pushover Error: {response.text}")
    return response.json()