import os
from dotenv import load_dotenv

load_dotenv()


def _get_int_env(name, default):
    value = os.getenv(name)
    if value in (None, ""):
        return default
    return int(value)


class Config:
    SECRET_KEY = os.getenv("SECRET_KEY", "change-this-secret-key")

    DB_HOST = os.getenv("DB_HOST")
    DB_PORT = _get_int_env("DB_PORT", 4000)
    DB_USER = os.getenv("DB_USER")
    DB_PASSWORD = os.getenv("DB_PASSWORD")
    DB_NAME = os.getenv("DB_NAME")
    DB_SSL = os.getenv("DB_SSL", "true").lower() in ("1", "true", "yes", "on")

    CLOUDINARY_CLOUD_NAME = os.getenv("CLOUDINARY_CLOUD_NAME")
    CLOUDINARY_API_KEY = os.getenv("CLOUDINARY_API_KEY")
    CLOUDINARY_API_SECRET = os.getenv("CLOUDINARY_API_SECRET")

    RESEND_API_KEY = os.getenv("RESEND_API_KEY")
    RESEND_FROM_EMAIL = os.getenv("RESEND_FROM_EMAIL")
    RESEND_TO_EMAIL = os.getenv("RESEND_TO_EMAIL")

    ADMIN_USERNAME = os.getenv("ADMIN_USERNAME")
    ADMIN_PASSWORD = os.getenv("ADMIN_PASSWORD")
