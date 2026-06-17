from datetime import datetime

from app.repositories.notification_setting_repository import (
    NotificationSettingRepository,
)
from app.repositories.user_profile_repository import UserProfileRepository
from app.services.line_service import LineService
from app.services.user_profile_service import UserProfileService
from app.services.weather_service import (
    WeatherService,
)


class NotificationService:

    @staticmethod
    def execute():
        current_time = (
            datetime.now()
            .strftime("%H:%M")
        )

        targets = (
            NotificationSettingRepository
            .find_notification_targets(
                current_time
            )
        )

        for target in targets:
            NotificationService.notify(target)


    @staticmethod
    def notify(target: dict):
        message = None
        ## 雨通知無効化の場合何もしない
        if target["ame_notification_enabled"] == False:
            return
        
        user_profile = UserProfileService.get_user_profile(target["user_id"])

        ## 過去に3回通知が失敗した場合何もしない
        if user_profile["line_fail_count_laundry"] >= 3:
            return
        
        weather = WeatherService.get_weather(target["weather_city_code"])

        if weather is None:
            return  # 天気データ未取得のためスキップ
        
        if target["notify_day"] == 0:
            if weather["today_telop"] == "雨":
                message = (
                    f"雨予報です☔\n"
                    f"{weather["today_chanceOfRain"]}"
                )

        if target["notify_day"] == 1:
            if weather["tomorrow_telop"] == "雨":
                message = (
                    f"雨予報です☔\n"
                    f"{weather["tomorrow_chanceOfRain"]}"
                )

        if message is None:
            return  # 通知不要

        try:

            LineService.push_message(
                line_id=user_profile["line_id"],
                message=message,
            )

            UserProfileRepository.reset_fail_count(
                user_profile["id"]
            )

        except Exception:

            UserProfileRepository.increment_fail_count(
                user_profile["id"]
            )