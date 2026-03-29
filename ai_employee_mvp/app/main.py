from fastapi import FastAPI

from app.config import settings
from app.routes.webhooks import router as webhook_router

app = FastAPI(title=settings.app_name, debug=settings.app_debug)
app.include_router(webhook_router)


@app.get("/")
def healthcheck():
    return {
        "app": settings.app_name,
        "env": settings.app_env,
        "status": "running",
        "architecture": "Understand -> Classify -> Map Event -> Trigger Action",
    }
