from aiogram import Dispatcher
from aiogram.fsm.storage.memory import MemoryStorage
import os
import requests

BOT_TOKEN = os.getenv("BOT_TOKEN")
SECRET_TOKEN = os.getenv("SECRET_TOKEN")
HOST = os.getenv("HOST")

response = requests.get(f"https://api.telegram.org/bot{BOT_TOKEN}/setWebhook?url=https://{HOST}/webhook/&secret_token={SECRET_TOKEN}")
print(response.json().get("description"))

dp = Dispatcher(storage=MemoryStorage())