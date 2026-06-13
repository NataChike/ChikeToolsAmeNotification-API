from fastapi import APIRouter, Depends

from app.dependencies.auth import get_current_user_id
from app.models.notification_setting.notification_setting_request import NotificationSettingRequest
from app.models.notification_setting.notification_setting_response import NotificationSettingResponse
from app.repositories.notification_setting_repository import NotificationSettingRepository
from app.services.notification_setting_service import NotificationSettingService

router = APIRouter(
    prefix="/api/ame-notification/notification-setting",
    tags=["Notification-setting"]
)

@router.post("/")
def add_notification_setting(
    request: NotificationSettingRequest,
    user_id: str = Depends(get_current_user_id)
    ):
    return NotificationSettingService.add_notification_setting(
    request,
    user_id
)

@router.get(
        "/",
        response_model=NotificationSettingResponse
        )
def get_notification_setting(user_id: str = Depends(get_current_user_id)):
    return NotificationSettingService.get_notification_setting(user_id)