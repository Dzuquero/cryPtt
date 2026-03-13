
from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session
from .db import get_db
from .service import PriceService
from .repository import PriceRepository

router = APIRouter()

def get_service(db: Session = Depends(get_db)):
    repo = PriceRepository(db)
    return PriceService(repo)

@router.get("/prices")
def get_all_prices(
    ticker: str = Query(...),
    service: PriceService = Depends(get_service),
):
    return service.get_all(ticker)

@router.get("/prices/latest")
def get_latest_price(
    ticker: str = Query(...),
    service: PriceService = Depends(get_service),
):
    return service.get_latest(ticker)
