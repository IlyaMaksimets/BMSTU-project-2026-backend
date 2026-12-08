from fastapi import APIRouter, Depends
from pydantic import BaseModel
from sqlalchemy.orm import Session

from db_connection import get_db

router = APIRouter(tags=["Pages"])


class MainPageResponse(BaseModel):
    message: str


class HomePageResponse(BaseModel):
    status: str


@router.post("/", response_model=MainPageResponse)
async def main_page(
    db: Session = Depends(get_db)
):
    return {"message": "Hello World"}


@router.post("/home", response_model=HomePageResponse)
async def home_page(
    db: Session = Depends(get_db)
):
    return {"status": "ok"}