from fastapi import APIRouter, Depends
from pydantic import BaseModel
from sqlalchemy.orm import Session

from app_dependencies import check_authorized
from db_connection import get_db

router = APIRouter(tags=["Profile"])


class ProfileResponse(BaseModel):
    status: str


@router.get("/profile", response_model=ProfileResponse)
async def profile_page(
    db: Session = Depends(get_db),
    _=Depends(check_authorized)
):
    return {"status": "ok"}