import pymysql
from config import Config


def get_db_connection():
    missing_config = [
        name for name, value in {
            "DB_HOST": Config.DB_HOST,
            "DB_USER": Config.DB_USER,
            "DB_PASSWORD": Config.DB_PASSWORD,
            "DB_NAME": Config.DB_NAME,
        }.items()
        if not value
    ]

    if missing_config:
        raise RuntimeError(
            "Konfigurasi database belum lengkap: "
            + ", ".join(missing_config)
        )

    connection_options = {
        "host": Config.DB_HOST,
        "port": Config.DB_PORT,
        "user": Config.DB_USER,
        "password": Config.DB_PASSWORD,
        "database": Config.DB_NAME,
        "cursorclass": pymysql.cursors.DictCursor,
        "connect_timeout": 10,
        "read_timeout": 10,
        "write_timeout": 10,
    }

    if Config.DB_SSL:
        connection_options["ssl"] = {}

    return pymysql.connect(**connection_options)
