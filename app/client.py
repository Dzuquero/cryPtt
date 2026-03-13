
import aiohttp
from .config import settings

class DeribitClient:

    async def fetch_price(self, ticker: str):

        params = {"index_name": ticker}

        async with aiohttp.ClientSession() as session:
            async with session.get(settings.DERIBIT_URL, params=params) as resp:

                data = await resp.json()

                if "result" not in data:
                    raise RuntimeError("Deribit response error")

                return float(data["result"]["index_price"])
