
from fastapi import FastAPI
from .api import router
from .db import create_tables

app = FastAPI(title="Crypto Price Service", version="1.0")

@app.on_event("startup")
def startup():
    create_tables()

app.include_router(router)
