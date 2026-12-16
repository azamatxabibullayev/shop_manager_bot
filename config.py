import os
from dotenv import load_dotenv

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

load_dotenv(os.path.join(BASE_DIR, ".env"))

BOT_TOKEN = os.getenv("BOT_TOKEN")
ADMIN_IDS = [int(i) for i in (x.strip() for x in os.getenv("ADMIN_IDS", "").split(",")) if i]
DATABASE = os.path.join(BASE_DIR, os.getenv("DATABASE") or "bot.db")
