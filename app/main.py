from fastapi import FastAPI
from app.routes import line_auth, notification_setting, place, weather
from fastapi.middleware.cors import CORSMiddleware

# プロジェクト名
app = FastAPI(title="ChikeToolsAmeNotifyAPI")

# ルーターを登録
app.include_router(line_auth.router)
app.include_router(notification_setting.router)
app.include_router(place.router)
app.include_router(weather.router)

# API呼び出し元のサーバ
origins = [
    "http://localhost:5173",  # React開発サーバー
]

# CORS用ミドルウェア
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)