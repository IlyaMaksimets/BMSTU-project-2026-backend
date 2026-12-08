from typing import Optional

from fastapi import APIRouter, Depends, status
from pydantic import BaseModel
from sqlalchemy.orm import Session

from app_dependencies import check_not_authorized
from db_connection import get_db
from db import *
from enums import *
router = APIRouter(tags=["Auth"])


class LoginPageRequest(BaseModel):
    username: str
    password: str

class RegisterPageRequest(BaseModel):
    username: str
    password: str
    nickname: str
    name: str
    second_name: str
    third_name: Optional[str] = None

class AuthPageResponse(BaseModel):
    status: str
    message: str


@router.post("/login", response_model=AuthPageResponse)
async def login_page(
    request: LoginPageRequest,
    db: Session = Depends(get_db),
    _=Depends(check_not_authorized)
):

    username = request.username
    password = request.password

    if login(db, username, password).status == DatabaseStatus.OK:
        return {"status": "ok", "message": "Login page"}


@router.post("/register", response_model=AuthPageResponse, status_code=status.HTTP_201_CREATED)
async def register_page(
    request: RegisterPageRequest,
    db: Session = Depends(get_db),
    _=Depends(check_not_authorized)
):

    username = request.username
    password = request.password
    nickname = request.nickname
    name = request.name
    second_name = request.second_name
    third_name = request.third_name

    if register(db, username, password, nickname, name, second_name, third_name) is not None:
        return {"status": "ok", "message": "Register page"}