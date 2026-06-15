import jwt
from datetime import datetime, timedelta, timezone
from ..config.settings import SUPABASE_JWT_SECRET
ALGORITHM = "HS256"


def create_access_token(user_id: int):

    payload = {
        "sub": str(user_id),
        "exp": datetime.now(timezone.utc) + timedelta(days=7)
    }

    return jwt.encode(
        payload,
        SUPABASE_JWT_SECRET,
        algorithm=ALGORITHM
    )