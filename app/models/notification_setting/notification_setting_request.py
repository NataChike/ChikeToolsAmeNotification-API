from datetime import time

from pydantic import BaseModel


class NotificationSettingRequest(BaseModel):
    city_code: int
    notify_day: int | None = None
    notify_time: str | None = None
    pickup_notification_enabled: bool = True
    ame_notification_enabled: bool = True
