import os
from dataclasses import dataclass


def _bool(name: str, default: bool) -> bool:
    value = os.getenv(name)
    if value is None:
        return default
    return value.strip().lower() in {"1", "true", "yes", "on"}


@dataclass(frozen=True)
class Settings:
    database_url: str | None
    redis_url: str
    jwt_secret: str | None
    kiosk_shared_secret: str | None
    session_secret: str | None
    require_kiosk_auth: bool
    local_only_llm: bool
    cors_origins: tuple[str, ...]
    hospital_id: int


def load_settings() -> Settings:
    origins = tuple(item.strip() for item in os.getenv("CORS_ORIGINS", "http://localhost:5173").split(",") if item.strip())
    return Settings(
        database_url=os.getenv("DATABASE_URL"),
        redis_url=os.getenv("REDIS_URL", "redis://127.0.0.1:6379/0"),
        jwt_secret=os.getenv("JWT_SECRET"),
        kiosk_shared_secret=os.getenv("KIOSK_SHARED_SECRET"),
        session_secret=os.getenv("SESSION_SECRET"),
        require_kiosk_auth=_bool("REQUIRE_KIOSK_AUTH", False),
        local_only_llm=_bool("LLM_LOCAL_ONLY", True),
        cors_origins=origins,
        hospital_id=int(os.getenv("HOSPITAL_ID", "1")),
    )


settings = load_settings()
