import requests

from app.config.settings import SUPABASE_SERVICE_ROLE_KEY, SUPABASE_URL

class LineAuthRepository:
    @staticmethod
    def find_by_line_id(line_id: str):
        url = (
            f"{SUPABASE_URL}"
            f"/rest/v1/user_profiles"
            f"?line_id=eq.{line_id}"
        )

        headers = {
            "apikey":
                SUPABASE_SERVICE_ROLE_KEY,
            "Authorization":
                f"Bearer "
                f"{SUPABASE_SERVICE_ROLE_KEY}"
        }

        response = requests.get(
            url,
            headers=headers
        )
        response.raise_for_status()
        data = response.json()
        return data[0] if data else None
    
    @staticmethod
    def add_line_id(user_id: str, line_id: str):
        url = (
            f"{SUPABASE_URL}"
            f"/rest/v1/user_profiles"
            f"?id=eq.{user_id}"
        )

        headers = {
            "apikey":
                SUPABASE_SERVICE_ROLE_KEY,
            "Authorization":
                f"Bearer "
                f"{SUPABASE_SERVICE_ROLE_KEY}",
            "Content-Type": "application/json",
            "Prefer": "return=representation"
        }

        response = requests.patch(
            url,
            headers=headers,
            json={"line_id":line_id}
        )
        response.raise_for_status()
        data = response.json()
        return data[0] if data else None