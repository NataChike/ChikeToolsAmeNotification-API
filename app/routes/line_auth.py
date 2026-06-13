from fastapi import APIRouter, Depends, HTTPException, Query
from fastapi.responses import RedirectResponse
from ..core.redis import redis_client
from ..dependencies.auth import get_current_user_id
from ..services.line_auth_service import LineAuthService
from ..config.settings import FRONTEND_URL

router = APIRouter(
    prefix="/api/ame-notification/line",
    tags=["Line"]
)

@router.get("/login")
def line_login(user_id: str = Depends(get_current_user_id)):
    state = LineAuthService.create_state()
    # Redisなどに保存
    redis_client.setex(
        f"line_state:{state}",
        600,
        user_id
    )

    url = LineAuthService.generate_login_url(
        state
    )

    return {"url": url}

@router.get("/callback")
async def line_callback(
    code: str = Query(...),
    state: str = Query(...),
):
    user_id = redis_client.get(
        f"line_state:{state}"
    )

    if not user_id:
        raise HTTPException(
            status_code=400,
            detail="Invalid state"
        )

    await LineAuthService.link_line_account(
        user_id,
        code
    )

    redis_client.delete(
        f"line_state:{state}"
    )

    return RedirectResponse(
        url=FRONTEND_URL
    )