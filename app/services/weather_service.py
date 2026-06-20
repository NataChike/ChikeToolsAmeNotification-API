import requests
import logging
from datetime import datetime, timezone

from app.loaders.city_master_loader import CityMasterLoader
from app.models.weather.weather_response import WeatherResponse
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
        response.raise_for_status()

        data = response.json()

        forecasts = data.get(
            "forecasts",
            []
        )
        body = {
            "city_code": city_code,
            "today_telop": (
                forecasts[0]["telop"]
                if len(forecasts) > 0
                else None
            ),
            "today_chance_of_rain": (
                forecasts[0]["chance_of_rain"]
                if len(forecasts) > 0
                else None
            ),
            "tomorrow_telop": (
                forecasts[1]["telop"]
                if len(forecasts) > 1
                else None
            ),
            "tomorrow_chance_of_rain": (
                forecasts[1]["chance_of_rain"]
                if len(forecasts) > 1
                else None
            ),
            "day_after_tomorrow_telop": (
                forecasts[2]["telop"]
                if len(forecasts) > 2
                else None
            ),
            "day_after_tomorrow_chance_of_rain": (
                forecasts[2]["chance_of_rain"]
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
        weather = WeatherRepository.get_by_city_code(city_code)
        if not weather:
            return None
        # city_codeから都道府県・市区町村を取得
        prefecture = None
        city = None
        cities = CityMasterLoader.load()
        for c in cities:
            if c["city_code"] == city_code:
                prefecture = c["prefecture"]
                city = c["city"]
                break

        return WeatherResponse(
            prefecture=prefecture,
            city=city,
            today_telop=weather.get("today_telop"),
            today_chance_of_rain=weather.get("today_chance_of_rain"),
            tomorrow_telop=weather.get("tomorrow_telop"),
            tomorrow_chance_of_rain=weather.get("tomorrow_chance_of_rain"),
            day_after_tomorrow_telop=weather.get("day_after_tomorrow_telop"),
            day_after_tomorrow_chance_of_rain=weather.get("day_after_tomorrow_chance_of_rain"),
        )