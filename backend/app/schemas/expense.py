import uuid
from datetime import date, datetime
from decimal import Decimal

from pydantic import BaseModel, ConfigDict


class ExpenseCreate(BaseModel):
    amount: Decimal
    currency: str
    category: str
    description: str | None = None
    date: date
    country: str | None = None


class ExpenseOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: uuid.UUID
    user_id: uuid.UUID
    amount: Decimal
    currency: str
    category: str
    description: str | None
    date: date
    country: str | None
    created_at: datetime
