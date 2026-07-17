import os
from dotenv import load_dotenv

load_dotenv()

basedir = os.path.abspath(os.path.dirname(__file__))


class Config:
    SECRET_KEY = os.environ.get("SECRET_KEY", "dev-secret-change-in-production")

    # Use ElephantSQL/Postgres URL in production via DATABASE_URL env var.
    # Falls back to local SQLite for development.
    _db_url = os.environ.get("DATABASE_URL", f"sqlite:///{os.path.join(basedir, 'freelanceiq.db')}")
    # ElephantSQL / Heroku-style URLs sometimes start with postgres:// — SQLAlchemy needs postgresql://
    if _db_url.startswith("postgres://"):
        _db_url = _db_url.replace("postgres://", "postgresql://", 1)

    SQLALCHEMY_DATABASE_URI = _db_url
    SQLALCHEMY_TRACK_MODIFICATIONS = False

    EXCHANGE_RATE_API_URL = "https://open.er-api.com/v6/latest/USD"
