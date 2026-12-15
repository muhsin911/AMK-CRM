from fastapi import FastAPI, Request

from app.core.config import get_settings

settings = get_settings()

app = FastAPI(
    title=settings.app_name,
    version="0.1.0",
    docs_url=f"{settings.api_prefix}/docs",
    redoc_url=f"{settings.api_prefix}/redoc",
    openapi_url=f"{settings.api_prefix}/openapi.json",
)


@app.get("/", include_in_schema=False)
def root(request: Request) -> dict[str, str]:
    return {"service": "amk-api", "status": "ok"}