
import asyncio
from celery import Celery
from .config import settings
from .client import DeribitClient
from .db import SessionLocal
from .repository import PriceRepository
from .service import PriceService

celery_app = Celery(
    "worker",
    broker=settings.REDIS_URL,
    backend=settings.REDIS_URL,
)

celery_app.conf.beat_schedule = {
    "collect-prices-every-minute": {
        "task": "app.worker.collect_prices",
        "schedule": 60.0,
    }
}

@celery_app.task
def collect_prices():
    asyncio.run(run())

async def run():

    client = DeribitClient()
    db = SessionLocal()

    repo = PriceRepository(db)
    service = PriceService(repo)

    try:
        for ticker in settings.TICKERS:
            price = await client.fetch_price(ticker)
            service.save_price(ticker, price)
    finally:
        db.close()
