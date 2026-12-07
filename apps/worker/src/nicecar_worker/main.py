from pydantic_settings import BaseSettings, SettingsConfigDict


class WorkerSettings(BaseSettings):
    model_config = SettingsConfigDict(env_prefix="NICECAR_WORKER_", extra="ignore")

    env: str = "local"
    poll_interval_seconds: int = 5


def health_snapshot() -> dict[str, str | int]:
    """Retorna estado mínimo do scaffold do worker."""
    cfg = WorkerSettings()
    return {
        "service": "nicecar-worker",
        "status": "ok",
        "environment": cfg.env,
        "poll_interval_seconds": cfg.poll_interval_seconds,
    }


def main() -> None:
    print(health_snapshot())


if __name__ == "__main__":
    main()
