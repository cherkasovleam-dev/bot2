from dotenv import load_dotenv
import os

load_dotenv()

TOKEN_TG=os.getenv("TELEGRAM_BOT_TOKEN")
W_API=os.getenv("WEATHER_API_KEY")
GMAIL=os.getenv("MAIL")
