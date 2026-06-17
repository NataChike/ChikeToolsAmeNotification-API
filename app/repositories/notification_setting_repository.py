import requests
from fastapi import HTTPException

from app.config.settings import (
    SUPABASE_SERVICE_ROLE_KEY,
    SUPABASE_URL,
)


class NotificationSettingRepository:
    @staticmethod
    def _headers():
        if not SUPABASE_URL or not SUPABASE_SERVICE_ROLE_KEY:
            raise HTTPException(
                status_code=500,
                detail="Supabase environment variables are not configured",
            )

        return {
            "apikey": SUPABASE_SERVICE_ROLE_KEY,
            "Authorization": f"Bearer {SUPABASE_SERVICE_ROLE_KEY}",
            "Content-Type": "application/json",
        }

    @staticmethod
    def get_by_user_id(user_id: str):
        url = (
            f"{SUPABASE_URL}"
            f"/rest/v1/laundry_notification_settings"
            f"?user_id=eq.{user_id}"
        )
        response = requests.get(
            url,
            headers=NotificationSettingRepository._headers(),
            timeout=10,
        )

        if response.status_code != 200:
            raise HTTPException(status_code=500, detail="Supabase read failed")

        data = response.json()
        return data[0] if data else None

    @staticmethod
    def insert(body: dict):
        url = (
            f"{SUPABASE_URL}"
            f"/rest/v1/laundry_notification_settings"
        )

        response = requests.post(
            url,
            json=body,
            headers={
                **NotificationSettingRepository._headers(),
                "Prefer": "return=representation",
            },
            timeout=10,
        )
        if response.status_code not in (200, 201):
            raise HTTPException(
                status_code=500,
                detail=f"Supabase save failed: {response.text}"
            )

        data = response.json()
        return data[0] if isinstance(data, list) else data

    @staticmethod
    def update(body: dict):
        url = (
            f"{SUPABASE_URL}"
            f"/rest/v1/laundry_notification_settings"
            f"?user_id=eq.{body['user_id']}"
        )

        response = requests.patch(
            url,
            json=body,
            headers={
                **NotificationSettingRepository._headers(),
                "Prefer": "return=representation",
            },
            timeout=10,
        )

        if response.status_code not in (200, 201):
            raise HTTPException(status_code=500, detail="Supabase save failed")

        data = response.json()
        return data[0] if isinstance(data, list) else data

    @staticmethod
    def find_notification_targets(time: str):
        url = (
            f"{SUPABASE_URL}"
            f"/rest/v1/laundry_notification_settings"
            f"?notify_time=eq.{time}"
        )
        response = requests.get(
            url,
            headers=NotificationSettingRepository._headers(),
            timeout=10,
        )

        if response.status_code != 200:
            raise HTTPException(status_code=500, detail="Supabase read failed")

        return response.json()

    @staticmethod
    def get_distinct_city_codes() -> list[str]:
        """
        通知設定に登録されている city_code を重複なく取得する。
        get_weather ジョブが天気データを更新する対象の取得に使用する。
        """
        url = (
            f"{SUPABASE_URL}"
            f"/rest/v1/laundry_notification_settings"
            f"?select=weather_city_code"
        )

        response = requests.get(
            url,
            headers=NotificationSettingRepository._headers(),
            timeout=10,
        )

        if response.status_code != 200:
            raise HTTPException(
                status_code=response.status_code,
                detail=response.text
    )

        data = response.json()

        # 重複を除いてリストで返す
        return list({
            row["weather_city_code"]
            for row in data
            if row.get("weather_city_code")
        })