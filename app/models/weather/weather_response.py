from pydantic import BaseModel
from datetime import datetime


class WeatherResponse(BaseModel):
    # city_code: str

    today_telop: str | None = None
    today_chance_of_rain: str | None = None
    tomorrow_telop: str | None = None
    tomorrow_chance_of_rain: str | None = None
    day_after_tomorrow_telop: str | None = None
    day_after_tomorrow_chance_of_rain: str | None = None
    # updated_at: datetime | None = None