from app.loaders.city_master_loader import (
    CityMasterLoader
)


class PlaceService:

    @staticmethod
    def get_prefectures():

        cities = CityMasterLoader.load()

        return sorted(
            {
                city["prefecture"]
                for city in cities
            }
        )

    @staticmethod
    def get_cities(prefecture: str):

        cities = CityMasterLoader.load()

        return [
            {
                "city": city["city"],
                "city_code": city["city_code"]
            }
            for city in cities
            if city["prefecture"] == prefecture
        ]