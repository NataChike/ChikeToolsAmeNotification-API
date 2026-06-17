import requests

from fastapi import HTTPException

from app.config.settings import (
    SUPABASE_URL,
    SUPABASE_SERVICE_ROLE_KEY,
)


class UserProfileRepository:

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
    def get_user_profile(user_id: str):

        url = (
            f"{SUPABASE_URL}"
            f"/rest/v1/user_profiles"
            f"?id=eq.{user_id}"
        )

        response = requests.get(
            url,
            headers=UserProfileRepository._headers()
        )

        if response.status_code != 200:

            raise HTTPException(
                status_code=500,
                detail="Supabase error"
            )

        data = response.json()

        if not data:

            raise HTTPException(
                status_code=404,
                detail="Profile not found"
            )

        return data[0]

    @staticmethod
    def increment_fail_count(
        user_id: str,
    ):
        """
        line_fail_count += 1
        """

        user = (
            UserProfileRepository
            .get_user_profile(user_id)
        )

        if not user:
            raise HTTPException(
                status_code=404,
                detail="user not found",
            )

        current_count = (
            user.get(
                "line_fail_count_laundry",
                0,
            )
        )

        url = (
            f"{SUPABASE_URL}"
            f"/rest/v1/user_profiles"
            f"?id=eq.{user_id}"
        )

        response = requests.patch(
            url,
            headers={
                **UserProfileRepository._headers(),
                "Prefer":
                    "return=representation",
            },
            json={
                "line_fail_count_laundry":
                    current_count + 1
            },
            timeout=10,
        )

        response.raise_for_status()

        data = response.json()

        return data[0] if data else None

    @staticmethod
    def reset_fail_count(
        user_id: str,
    ):
        """
        line_fail_count = 0
        """

        url = (
            f"{SUPABASE_URL}"
            f"/rest/v1/user_profiles"
            f"?id=eq.{user_id}"
        )

        response = requests.patch(
            url,
            headers={
                **UserProfileRepository._headers(),
                "Prefer":
                    "return=representation",
            },
            json={
                "line_fail_count_laundry": 0
            },
            timeout=10,
        )

        response.raise_for_status()

        data = response.json()

        return data[0] if data else None