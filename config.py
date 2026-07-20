"""Database settings.

Values come from environment variables so that real credentials never live
in source control. The defaults here are local-development only.
"""

import os

DB_HOST = os.getenv("DB_HOST", "localhost")
DB_PORT = int(os.getenv("DB_PORT", "5432"))
DB_NAME = os.getenv("DB_NAME", "myapp_dev")
DB_USER = os.getenv("DB_USER", "postgres")
DB_PASSWORD = os.getenv("DB_PASSWORD", "")

# Connection pool
POOL_MIN_SIZE = int(os.getenv("DB_POOL_MIN", "1"))
POOL_MAX_SIZE = int(os.getenv("DB_POOL_MAX", "10"))
CONNECT_TIMEOUT = int(os.getenv("DB_CONNECT_TIMEOUT", "10"))  # seconds

DEBUG = os.getenv("DEBUG", "false").lower() == "true"


def database_url():
    """Build a SQLAlchemy-style connection URL from the settings above."""
    auth = f"{DB_USER}:{DB_PASSWORD}" if DB_PASSWORD else DB_USER
    return f"postgresql://{auth}@{DB_HOST}:{DB_PORT}/{DB_NAME}"


if __name__ == "__main__":
    print(f"host     : {DB_HOST}:{DB_PORT}")
    print(f"database : {DB_NAME}")
    print(f"user     : {DB_USER}")
    print(f"password : {'set' if DB_PASSWORD else 'not set'}")
    print(f"debug    : {DEBUG}")
