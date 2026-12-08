import os

BASE_DIR = os.path.abspath(os.path.dirname(__file__))


class Config:
    SECRET_KEY = os.environ.get("SECRET_KEY", "ymp-karnataka-india-guidance-secret-2026")
    # Supports PostgreSQL or MySQL via DATABASE_URL, defaulting to local SQLite for zero-config startup
    SQLALCHEMY_DATABASE_URI = os.environ.get(
        "DATABASE_URL",
        f"sqlite:///{os.path.join(BASE_DIR, 'instance', 'ymp.db')}",
    )
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    LAST_VERIFIED_DEFAULT = "December 2026"
