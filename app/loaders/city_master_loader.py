import json
from pathlib import Path


class CityMasterLoader:

    _cities = None

# jsonからcity_codeをロード
    @classmethod
    def load(cls):

        if cls._cities is None:

            path = (
                Path(__file__).parent.parent
                / "data"
                / "weather_city_codes.json"
            )

            with open(
                path,
                encoding="utf-8"
            ) as f:
                cls._cities = json.load(f)

        return cls._cities