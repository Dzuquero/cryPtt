
# Crypto Price Service

Collect BTC and ETH index price from Deribit every minute.

## Tech stack

FastAPI
PostgreSQL
Celery
Redis
aiohttp
SQLAlchemy
Docker
Alembic
Pytest

## Run

docker compose up --build

API:

http://localhost:8000/docs

## Architecture

API -> Service -> Repository -> Database

Background jobs handled by Celery.

## Design decisions

### Celery

Used for periodic tasks and background processing.

### aiohttp

Async HTTP client for non-blocking requests.

### Repository pattern

Isolates DB logic and improves testability.

### Docker

Ensures reproducible environment.
