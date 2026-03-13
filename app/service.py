
import time
from fastapi import HTTPException
from .repository import PriceRepository

class PriceService:

    def __init__(self, repo: PriceRepository):
        self.repo = repo

    def save_price(self, ticker, price):

        ts = int(time.time())

        return self.repo.save(ticker, price, ts)

    def get_all(self, ticker):

        return self.repo.get_all(ticker)

    def get_latest(self, ticker):

        result = self.repo.get_latest(ticker)

        if not result:
            raise HTTPException(404, "No data")

        return result
