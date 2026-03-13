
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
from sqlalchemy.exc import OperationalError
import time

from .config import settings

Base = declarative_base()

engine = create_engine(settings.DATABASE_URL, pool_pre_ping=True)

SessionLocal = sessionmaker(bind=engine)


def wait_for_db():

    for _ in range(10):
        try:
            conn = engine.connect()
            conn.close()
            return
        except OperationalError:
            print("Waiting for database...")
            time.sleep(2)

    raise Exception("Database not available")


def create_tables():

    wait_for_db()

    Base.metadata.create_all(bind=engine)


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
