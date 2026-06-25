import jwt
import httpx
from datetime import datetime, timedelta
from fastapi import Header, HTTPException
from app.config.settings import SUPABASE_JWKS_URL

_cache = {"keys": None, "updated_at": None}

def get_public_keys():
    now = datetime.now()
    if (
        _cache["keys"] is None or
        now - _cache["updated_at"] > timedelta(hours=1)
    ):
        # JWKSエンドポイントから再取得
        response = httpx.get(SUPABASE_JWKS_URL)
        jwks = response.json()
        keys = []
        for key_data in jwks["keys"]:
            public_key = jwt.algorithms.ECAlgorithm.from_jwk(key_data)
            keys.append((key_data.get("kid"), public_key))
        _cache["keys"] = keys
        _cache["updated_at"] = now
    
    return _cache["keys"]


def get_current_user_id(
    authorization: str = Header(...)
) -> str:

    try:
        access_token = authorization.replace("Bearer ", "")

        # ヘッダーからkidを取得
        unverified_header = jwt.get_unverified_header(access_token)
        kid = unverified_header.get("kid")

        # kidに一致する公開鍵を探す
        public_keys = get_public_keys()
        public_key = None
        for key_kid, key in public_keys:
            if key_kid == kid:
                public_key = key
                break

        if not public_key:
            raise HTTPException(
                status_code=401,
                detail="Public key not found"
            )

        payload = jwt.decode(
            access_token,
            public_key,
            algorithms=["ES256"],
            audience="authenticated"
        )

        return payload["sub"]

    except jwt.ExpiredSignatureError:
        raise HTTPException(
            status_code=401,
            detail="Token expired"
        )
    except Exception:
        raise HTTPException(
            status_code=401,
            detail="Invalid token"
        )