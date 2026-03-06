from typing import Annotated

from fastapi import APIRouter, Depends, status
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.database import get_db
from app.models.expense import Expense
from app.models.user import User
from app.schemas.expense import ExpenseCreate, ExpenseOut
from app.services.auth import get_current_user

router = APIRouter(tags=["expenses"])


@router.get("", response_model=list[ExpenseOut])
async def list_expenses(
    current_user: Annotated[User, Depends(get_current_user)],
    db: Annotated[AsyncSession, Depends(get_db)],
) -> list[Expense]:
    """Return all expenses for the authenticated user, newest first."""
    result = await db.execute(
        select(Expense)
        .where(Expense.user_id == current_user.id)
        .order_by(Expense.date.desc(), Expense.created_at.desc())
    )
    return list(result.scalars().all())


@router.post("", response_model=ExpenseOut, status_code=status.HTTP_201_CREATED)
async def create_expense(
    payload: ExpenseCreate,
    current_user: Annotated[User, Depends(get_current_user)],
    db: Annotated[AsyncSession, Depends(get_db)],
) -> Expense:
    """Create a new expense for the authenticated user."""
    expense = Expense(
        user_id=current_user.id,
        amount=payload.amount,
        currency=payload.currency.upper(),
        category=payload.category,
        description=payload.description,
        date=payload.date,
        country=payload.country.upper() if payload.country else None,
    )
    db.add(expense)
    await db.commit()
    await db.refresh(expense)
    return expense
