from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from config.settings import (
    DB_URL, DB_NAME, DB_USER, DB_PASSWORD, DB_HOST, DB_PORT
)
from database.models import Base
import pymysql


def create_database_if_not_exists():
    """
    Connects to MySQL and creates the database if it doesn't exist.
    """
    connection = pymysql.connect(
        host=DB_HOST,
        user=DB_USER,
        password=DB_PASSWORD,
        port=int(DB_PORT)
    )
    with connection.cursor() as cursor:
        cursor.execute(
            f"CREATE DATABASE IF NOT EXISTS `{DB_NAME}` "
            "CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;"
        )
    connection.close()
    print(f"✅ Database '{DB_NAME}' ensured.")


def init_db():
    """
    Initializes the database and creates tables if not exist.
    """
    # Step 1: Create DB if needed
    create_database_if_not_exists()

    # Step 2: Create engine
    myengine = create_engine(DB_URL, echo=False, pool_pre_ping=True)

    # Step 3: Create tables (if not exist)
    Base.metadata.create_all(myengine)
    print(f"✅ Tables created or already exist in '{DB_NAME}'.")

    return myengine


# Step 4: Create Session factory
engine = create_engine(DB_URL, echo=False, pool_pre_ping=True)
Session = sessionmaker(bind=engine)
