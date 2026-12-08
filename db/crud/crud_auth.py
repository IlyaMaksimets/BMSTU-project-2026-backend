from sqlalchemy.orm import Session
from sqlalchemy import select
from db.models.user import User
from db.models.session import Session as UserSession
from .crud_users import create_user
import uuid
from datetime import datetime
from passlib.context import CryptContext
from enums import *

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")


def verify_password(plain_password: str, hashed_password: str) -> bool:
    return pwd_context.verify(plain_password, hashed_password)


def get_password_hash(password: str) -> str:
    return pwd_context.hash(password)


def save_session_to_db(db: Session, user_id: uuid.UUID, expires_at: datetime) -> UserSession:
    db_session = UserSession(user_id=user_id, expires_at=expires_at)
    db.add(db_session)
    db.commit()
    db.refresh(db_session)
    return db_session


def login(db: Session, login: str, password: str) -> DatabaseResponse:
    stmt = select(User).where(User.login == login)
    db_user = db.scalars(stmt).first()

    if not db_user:
        return DatabaseResponse(DatabaseStatus.USER_NOT_FOUND)

    if not verify_password(password, db_user.password):
        return DatabaseResponse(DatabaseStatus.PASSWORD_INCORRECT)

    return DatabaseResponse(DatabaseStatus.OK)


def register(db: Session, login: str, password: str, nickname: str, name: str, second_name: str,
             third_name: str) -> DatabaseResponse:
    stmt = select(User).where(User.login == login)
    db_user = db.scalars(stmt).first()

    if db_user:
        return DatabaseResponse(DatabaseStatus.USER_ALREADY_EXISTS)

    settings_id = uuid.uuid4()
    create_user(db, login, password, settings_id, nickname, name, second_name, third_name, StaffRole.COMMON)

    return DatabaseResponse(DatabaseStatus.OK)
