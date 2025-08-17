import requests
import json
from telegram import *
from telegram.ext import *

token = "REDACTED_TELEGRAM_BOT_TOKEN"

response = requests.get("https://api.telegram.org/bot" + token + "/getUpdates").json()
id = response["result"][0]["message"]["chat"]["id"]

res = requests.post("https://api.telegram.org/bot" + token + "/sendMessage", data={"chat_id": id, "text": "Hello, world!"})
print(res.text)