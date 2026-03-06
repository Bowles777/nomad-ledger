import json
from contextlib import asynccontextmanager
from decimal import Decimal

import httpx
import redis.asyncio as aioredis

from app.config import get_settings

settings = get_settings()


@asynccontextmanager
async def get_redis():
    client = aioredis.from_url(settings.redis_url, decode_responses=True)
    try:
        yield client
    finally:
        await client.aclose()


async def get_exchange_rates(base: str) -> dict[str, float]:
    """Fetch exchange rates for a base currency, with Redis caching (TTL 1h)."""
    cache_key = f"rates:{base.upper()}"

    async with get_redis() as redis:
        cached = await redis.get(cache_key)
        if cached:
            return json.loads(cached)

        async with httpx.AsyncClient() as client:
            response = await client.get(
                f"https://api.frankfurter.app/latest?from={base.upper()}"
            )
            response.raise_for_status()
            data = response.json()

        rates: dict[str, float] = data.get("rates", {})
        rates[base.upper()] = 1.0

        await redis.set(cache_key, json.dumps(rates), ex=3600)

    return rates


async def convert_amount(
    amount: Decimal, from_currency: str, to_currency: str
) -> Decimal:
    """Convert an amount from one currency to another using live exchange rates."""
    if from_currency.upper() == to_currency.upper():
        return amount

    rates = await get_exchange_rates(from_currency)
    rate = rates.get(to_currency.upper())
    if rate is None:
        raise ValueError(f"No rate found for {to_currency}")

    return (amount * Decimal(str(rate))).quantize(Decimal("0.0001"))
