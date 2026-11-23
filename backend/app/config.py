from pydantic import field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    app_env: str = "local"
    database_url: str = "postgresql+psycopg://docintel:docintel@localhost:5432/docintel"
    google_api_key: str = ""
    cors_origins: str = "http://localhost:3000"
    upload_dir: str = "uploads"
    max_upload_mb: int = 20

    @field_validator("database_url")
    @classmethod
    def use_psycopg_driver(cls, url: str) -> str:
        """Accept the plain postgres:// or postgresql:// URLs that hosts such as Neon hand out.

        SQLAlchemy would pick psycopg2 for those, but this app installs psycopg 3.
        """
        for scheme in ("postgresql://", "postgres://"):
            if url.startswith(scheme):
                return "postgresql+psycopg://" + url[len(scheme):]
        return url

    @property
    def cors_origins_list(self) -> list[str]:
        return [o.strip() for o in self.cors_origins.split(",") if o.strip()]


settings = Settings()
