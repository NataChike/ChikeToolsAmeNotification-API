import secrets
import httpx
from ..repositories.line_auth_repository import LineAuthRepository
from app.config.settings import (
    LINE_CHANNEL_ID,
    LINE_CHANNEL_SECRET,
    LINE_REDIRECT_URI,
)
from app.core.security import create_access_token


class LineAuthService:
    @staticmethod
    def create_state():
        return secrets.token_urlsafe(32)

    @staticmethod
    def generate_login_url(state: str):
        nonce = secrets.token_urlsafe(32)

        return (
        "https://access.line.me/oauth2/v2.1/authorize"
        f"?response_type=code"
        f"&client_id={LINE_CHANNEL_ID}"
        f"&redirect_uri={LINE_REDIRECT_URI}"
        f"&state={state}"
        f"&scope=profile%20openid"
        f"&nonce={nonce}"
    )

    @staticmethod
    async def get_access_token(code: str):

        async with httpx.AsyncClient() as client:

            response = await client.post(
                "https://api.line.me/oauth2/v2.1/token",
                data={
                    "grant_type": "authorization_code",
                    "client_id": LINE_CHANNEL_ID,
                    "client_secret": LINE_CHANNEL_SECRET,
                    "redirect_uri": LINE_REDIRECT_URI,
                    "code": code,
                },
            )

        return response.json()

    @staticmethod
    async def get_profile(access_token: str):

        async with httpx.AsyncClient() as client:

            response = await client.get(
                "https://api.line.me/v2/profile",
                headers={
                    "Authorization": f"Bearer {access_token}"
                }
            )
        response.raise_for_status()

        return response.json()

    @staticmethod
    async def link_line_account(user_id: str,code: str):
        token_data = await LineAuthService.get_access_token(code)
        print(f"token_data:{token_data}", flush=True)
        profile = await LineAuthService.get_profile(token_data["access_token"])
        line_id = profile["userId"]
        already_linked = LineAuthRepository.find_by_line_id(line_id)

        if(already_linked and str(already_linked["id"]) != str(user_id)):
            raise Exception("このLINEアカウントは既に連携されています")

        LineAuthRepository.add_line_id(user_id, line_id)