import requests

from app.config.settings import (
    LINE_CHANNEL_ACCESS_TOKEN,
)


class LineService:

    @staticmethod
    def push_message(
        line_id: str,
        message: str,
    ):

        url = (
            "https://api.line.me/v2/bot/message/push"
        )

        headers = {
            "Authorization":
                f"Bearer {LINE_CHANNEL_ACCESS_TOKEN}",
            "Content-Type":
                "application/json",
        }

        body = {
            "to": line_id,
            "messages": [
                {
                    "type": "text",
                    "text": message,
                }
            ],
        }

        response = requests.post(
            url,
            headers=headers,
            json=body,
            timeout=10,
        )

        response.raise_for_status()

        return response.json() if response.text else {}