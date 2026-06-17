import requests

from fastapi import HTTPException

from app.config.settings import (
    SUPABASE_URL,
    SUPABASE_SERVICE_ROLE_KEY,
)


class WeatherRepository:

    @staticmethod
    def _headers():

        return {
            "apikey": SUPABASE_SERVICE_ROLE_KEY,
            "Authorization":
                f"Bearer {SUPABASE_SERVICE_ROLE_KEY}",
            "Content-Type":
                "application/json",
        }

    @staticmethod
    def upsert_weather(
        body: dict
    ):

        url = (
            f"{SUPABASE_URL}"
            f"/rest/v1/weather_cache"
            f"?city_code=eq.{body['city_code']}"
        )

        response = requests.patch(
            url,
            headers={
                **WeatherRepository._headers(),
                "Prefer":
                    "return=representation",
            },
            json=body,
            timeout=10,
        )

        response.raise_for_status()

        data = response.json()

        return data[0] if data else None

    @staticmethod
    def insert_weather(
        body: dict
    ):

        url = (
            f"{SUPABASE_URL}"
            f"/rest/v1/weather_cache"
        )

        response = requests.post(
            url,
            headers={
                **WeatherRepository._headers(),
                "Prefer":
                    "return=representation",
            },
            json=body,
            timeout=10,
        )

        response.raise_for_status()

        data = response.json()

        return data[0] if data else None

    @staticmethod
    def get_by_city_code(
        city_code: str
    ):

        url = (
            f"{SUPABASE_URL}"
            f"/rest/v1/weather_cache"
            f"?city_code=eq.{city_code}"
        )

        response = requests.get(
            url,
            headers=
                WeatherRepository._headers(),
            timeout=10,
        )
        print("URL =", url)
        print("STATUS =", response.status_code)
        print("BODY =", response.text)
        response.raise_for_status()

        data = response.json()

        return data[0] if data else None