
from sqlalchemy import select, desc
from sqlalchemy.orm import Session
from .models import Price

class PriceRepository:

    def __init__(self, db: Session):
        self.db = db

    def save(self, ticker, price, timestamp):

        obj = Price(
            ticker=ticker,
            price=price,
            timestamp=timestamp,
        )

        self.db.add(obj)
        self.db.commit()
        self.db.refresh(obj)

        return obj

    def get_all(self, ticker):

        stmt = select(Price).where(Price.ticker == ticker)

        return list(self.db.scalars(stmt))

    def get_latest(self, ticker):

        stmt = (
            select(Price)
            .where(Price.ticker == ticker)
            .order_by(desc(Price.timestamp))
            .limit(1)
        )

        return self.db.scalar(stmt)
