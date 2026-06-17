from app.services.weather_service import (
    WeatherService
)

from app.repositories.notification_setting_repository import (
    NotificationSettingRepository
)


def main():

    city_codes = (
        NotificationSettingRepository
        .get_distinct_city_codes()
    )
    print("city_codes =", city_codes)
    for city_code in city_codes:

        try:

            WeatherService.fetch_weather(
                city_code
            )

            print(
                f"updated: {city_code}"
            )

        except Exception as e:

            print(
                f"error: {city_code}"
            )
            print(e)


if __name__ == "__main__":
    main()