from datetime import datetime
import json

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
        
        weather = WeatherService.get_weather(target["city_code"])

        if weather is None:
            return  # 天気データ未取得のためスキップ
        
        if target["notify_day"] == 0:
            if "雨" in weather["today_telop"]:
                chance_of_rain = json.loads(weather["today_chance_of_rain"])
                message = (
                    f"今日の{weather["prefecture"]}{weather["city"]}の天気予報は{weather["today_telop"]}です☔\n"
                    "外干ししていたら中に避難させましょう"
                    "降水確率は以下の通りです。\n"
                    f"0時～6時：{chance_of_rain.get('T00_06', '--')}\n"
                    f"6時～12時：{chance_of_rain.get('T06_12', '--')}\n"
                    f"12時～18時：{chance_of_rain.get('T12_18', '--')}\n"
                    f"18時～24時：{chance_of_rain.get('T18_24', '--')}"
                )

        if target["notify_day"] == 1:
            if "雨" in weather["tomorrow_telop"]:
                chance_of_rain = json.loads(weather["today_chance_of_rain"])
                message = (
                    f"明日の{weather["prefecture"]}{weather["city"]}の天気予報は{weather["tomorrow_telop"]}です☔\n"
                    "外干ししていたら中に避難させましょう"
                    "降水確率は以下の通りです。\n"
                    f"0時～6時：{chance_of_rain.get('T00_06', '--')}\n"
                    f"6時～12時：{chance_of_rain.get('T06_12', '--')}\n"
                    f"12時～18時：{chance_of_rain.get('T12_18', '--')}\n"
                    f"18時～24時：{chance_of_rain.get('T18_24', '--')}"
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