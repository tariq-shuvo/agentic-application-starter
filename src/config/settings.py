import os
from dataclasses import dataclass


@dataclass(frozen=True)
class Settings:
    """Application runtime configuration loaded from environment variables."""

    app_env: str
    app_port: int
    database_url: str
    secret_key: str

    @classmethod
    def from_env(cls) -> "Settings":
        """Build Settings using safe defaults for local development."""
        return cls(
            app_env=os.getenv("APP_ENV", "development"),
            app_port=int(os.getenv("APP_PORT", "8000")),
            database_url=os.getenv("DATABASE_URL", "sqlite:///./dev.db"),
            secret_key=os.getenv("SECRET_KEY", "dev-secret-change-in-prod"),
        )