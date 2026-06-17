import requests
import logging
from datetime import datetime, timezone

from app.repositories.weather_repository import (
    WeatherRepository
)
from ..config.settings import WEATHER_API_BASE_URL

logging.basicConfig(
    level=logging.INFO,
    format=(
        "%(asctime)s "
        "[%(levelname)s] "
        "%(message)s"
    ),
)

logger = logging.getLogger(__name__)
class WeatherService:

    @staticmethod
    def fetch_weather(
        city_code: str
    ):

        response = requests.get(
            WEATHER_API_BASE_URL,
            params={
                "city": city_code
            },
            timeout=10,
        )
        logger.info(f"response:{response}")
        response.raise_for_status()

        data = response.json()

        forecasts = data.get(
            "forecasts",
            []
        )
        print()
        body = {
            "city_code": city_code,
            "today_telop": (
                forecasts[0]["telop"]
                if len(forecasts) > 0
                else None
            ),
            "today_chanceOfRain": (
                forecasts[0]["chanceOfRain"]
                if len(forecasts) > 0
                else None
            ),
            "tomorrow_telop": (
                forecasts[1]["telop"]
                if len(forecasts) > 1
                else None
            ),
            "tomorrow_chanceOfRain": (
                forecasts[1]["chanceOfRain"]
                if len(forecasts) > 1
                else None
            ),
            "day_after_tomorrow_telop": (
                forecasts[2]["telop"]
                if len(forecasts) > 2
                else None
            ),
            "day_after_tomorrow_chanceOfRain": (
                forecasts[2]["chanceOfRain"]
                if len(forecasts) > 2
                else None
            ),
            "updated_at":
                datetime.now(timezone.utc).isoformat()
        }

        weather = (
            WeatherRepository
            .get_by_city_code(
                city_code
            )
        )

        if weather:

            return (
                WeatherRepository
                .upsert_weather(body)
            )

        return (
            WeatherRepository
            .insert_weather(body)
        )
    
    @staticmethod
    def get_weather(city_code: str):
        return WeatherRepository.get_by_city_code(city_code)