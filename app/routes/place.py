from fastapi import APIRouter

from app.services.place_service import PlaceService

router = APIRouter(
    prefix="/api/ame-notification/place",
    tags=["Weather"]
)


@router.get("/prefectures")
def get_prefectures():
    return PlaceService.get_prefectures()

@router.get("/cities")
def get_cities(prefecture: str):

    return PlaceService.get_cities(
        prefecture
    )