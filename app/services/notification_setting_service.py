
from fastapi import Depends, HTTPException

from app.models.notification_setting.notification_setting_request import NotificationSettingRequest
from app.repositories.notification_setting_repository import NotificationSettingRepository


class NotificationSettingService:
    @staticmethod
    def add_notification_setting(
        request: NotificationSettingRequest,
        user_id: str
        ):

        body = {
            **request.model_dump(),
            "user_id": user_id
        }
        print("body:" + body)
        print("bodytype:" + type(body["notify_time"]))
        if NotificationSettingRepository.get_by_user_id(user_id):
            return NotificationSettingRepository.update(body)

        return NotificationSettingRepository.insert(body)
    
    @staticmethod
    def get_notification_setting(user_id: str):
        setting = NotificationSettingRepository.get_by_user_id(user_id)

        if not setting:
            raise HTTPException(
                status_code=404,
                detail="notification setting not found"
            )

        return setting