import os
from dotenv import load_dotenv

load_dotenv()

TOKEN = os.getenv("TOKEN")

if not TOKEN:
    raise ValueError("Не задан TOKEN в файле .env")

WORKER_ID = os.getenv("WORKER_ID")

if not WORKER_ID:
    raise ValueError("Не задан WORKER_ID в файле .env")
