import logging
from app.services.weather_service import (
    WeatherService
)

from app.repositories.notification_setting_repository import (
    NotificationSettingRepository
)

logging.basicConfig(
    level=logging.INFO,
    format=(
        "%(asctime)s "
        "[%(levelname)s] "
        "%(message)s"
    ),
)

logger = logging.getLogger(__name__)


def main():
    logger.info(
        "get weather job started"
    )
    try:
        city_codes = (
            NotificationSettingRepository
            .get_distinct_city_codes()
        )
        if not city_codes:
            logger.info(
                "no city codes found"
            )
            return

        success_count = 0
        error_count = 0

        for city_code in city_codes:
            try:
                WeatherService.fetch_weather(
                    city_code
                )
                success_count += 1
                logger.info(
                    f"weather updated: {city_code}"
                )

            except Exception as e:
                error_count += 1
                logger.exception(
                    f"weather update failed: {city_code}"
                )

        logger.info(
            f"get weather job completed "
            f"(success={success_count}, "
            f"error={error_count})"
        )

    except Exception as e:
        logger.exception(
            f"get weather job failed: {e}"
        )


if __name__ == "__main__":
    main()