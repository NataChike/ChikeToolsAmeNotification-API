import os
from dotenv import load_dotenv
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent.parent

load_dotenv(
    BASE_DIR / ".env"
)
SUPABASE_URL = os.getenv("SUPABASE_URL", "").rstrip("/")
SUPABASE_SERVICE_ROLE_KEY = os.getenv("SUPABASE_SERVICE_ROLE_KEY", "")
print("SUPABASE_URL=", SUPABASE_URL)
print("SUPABASE_SERVICE_ROLE_KEY=", SUPABASE_SERVICE_ROLE_KEY)
LINE_CHANNEL_ID = os.getenv("LINE_CHANNEL_ID", "")
LINE_CHANNEL_SECRET = os.getenv("LINE_CHANNEL_SECRET", "")
LINE_REDIRECT_URI = os.getenv("LINE_REDIRECT_URI", "")
LINE_CHANNEL_ACCESS_TOKEN = os.getenv(
    "LINE_CHANNEL_ACCESS_TOKEN",
    os.getenv("LINE_CHANNEL_ACCESS_TOKEN", ""),
)

REDIS_HOST = os.getenv("REDIS_HOST", "")
REDIS_PORT = os.getenv("REDIS_PORT", "")

WEATHER_API_BASE_URL = os.getenv(
    "WEATHER_API_BASE_URL",
    "https://weather.tsukumijima.net/api/forecast/city",
)

FRONTEND_URL = "https://chiketools.com/ame-notification"