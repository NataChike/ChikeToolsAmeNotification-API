from fastapi import APIRouter

from app.services.weather_service import WeatherService

router = APIRouter(
    prefix="/api/ame-notification/weather",
    tags=["Weather"]
)

@router.get("/")
def get_weather(city_code :str):
    return WeatherService.get_weather(city_code)