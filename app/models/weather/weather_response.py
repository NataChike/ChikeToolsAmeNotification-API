from pydantic import BaseModel


class WeatherResponse(BaseModel):
    prefecture: str | None = None
    city: str | None = None
    today_telop: str | None = None
    today_chance_of_rain: str | None = None
    tomorrow_telop: str | None = None
    tomorrow_chance_of_rain: str | None = None
    day_after_tomorrow_telop: str | None = None
    day_after_tomorrow_chance_of_rain: str | None = None