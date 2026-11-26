from fastapi import FastAPI
from src.config.settings import Settings

# Initialize settings once via factory method to keep startup predictable
settings = Settings.from_env()
app = FastAPI(title="Application API", version="0.1.0")


@app.get("/health")
def health_check() -> dict[str, str]:
    """Return service status and active environment for container healthchecks."""
    return {"status": "ok", "env": settings.app_env}