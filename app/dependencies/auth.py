import jwt

from fastapi import Header
from fastapi import HTTPException

def get_current_user_id(
    authorization: str = Header(...)
) -> str:

    try:

        access_token = authorization.replace(
            "Bearer ",
            ""
        )

        payload = jwt.decode(
            access_token,
            options={
                "verify_signature": False
            }
        )

        return payload["sub"]

    except jwt.ExpiredSignatureError:

        raise HTTPException(
            status_code=401,
            detail="Token has expired"
        )

    except jwt.InvalidTokenError:

        raise HTTPException(
            status_code=401,
            detail="Invalid token"
        )