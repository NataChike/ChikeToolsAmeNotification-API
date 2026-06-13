from datetime import time

from pydantic import BaseModel


class NotificationSettingRequest(BaseModel):
    city_code: int
    notify_day: int | None = None
    notify_time: time | None = None
    pickup_notification_enable: bool = True
    ame_notification_enable: bool = True
