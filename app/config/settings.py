import os

SUPABASE_URL = os.getenv("SUPABASE_URL", "").rstrip("/")
SUPABASE_SERVICE_ROLE_KEY = os.getenv("SUPABASE_SERVICE_ROLE_KEY", "")

LINE_CHANNEL_ID = os.getenv("LINE_CHANNEL_ID", "")
LINE_CHANNEL_SECRET = os.getenv("LINE_CHANNEL_SECRET", "")
LINE_REDIRECT_URI = os.getenv("LINE_REDIRECT_URI", "")
LINE_CHANNEL_ACCESS_TOKEN = os.getenv(
    "LINE_CHANNEL_ACCESS_TOKEN",
    os.getenv("YOUR_CHANNEL_ACCESS_TOKEN", ""),
)

REDIS_HOST = os.getenv("REDIS_HOST", "")
REDIS_PORT = os.getenv("REDIS_PORT", "")

WEATHER_API_BASE_URL = os.getenv(
    "WEATHER_API_BASE_URL",
    "https://weather.tsukumijima.net/api/forecast/city",
)

SECRET_KEY = os.getenv("SECRET_KEY", "")

FRONTEND_URL = "https://chiketools.com/ame-notification"