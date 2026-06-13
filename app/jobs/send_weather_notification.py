import logging

from app.services.notification_service import (
    NotificationService,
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
        "weather notification job started"
    )

    try:

        NotificationService.execute()

        logger.info(
            "weather notification job completed"
        )

    except Exception as e:

        logger.exception(
            f"weather notification job failed: {e}"
        )


if __name__ == "__main__":
    main()