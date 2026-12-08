import uuid
from sqlalchemy.orm import Session
from sqlalchemy import select
from db.models.user import User
from enums import DatabaseResponse, DatabaseStatus


def get_user_by_id(db: Session, user_id: uuid.UUID) -> DatabaseResponse:
    stmt = select(User).where(User.id == user_id)
    user = db.scalars(stmt).first()
    if user is None:
        return DatabaseResponse(DatabaseStatus.USER_NOT_FOUND)
    return DatabaseResponse(DatabaseStatus.OK, body={"user": user})


def get_user_by_login(db: Session, login: str) -> DatabaseResponse:
    stmt = select(User).where(User.login == login)
    user = db.scalars(stmt).first()
    if user is None:
        return DatabaseResponse(DatabaseStatus.USER_NOT_FOUND)
    return DatabaseResponse(DatabaseStatus.OK, body={"user": user})


def get_user_by_nickname(db: Session, nickname: str) -> User | None:
    stmt = select(User).where(User.nickname == nickname)
    return db.scalars(stmt).first()


def create_user(db: Session, login: str, password: str, settings_id: uuid.UUID, nickname: str, name: str,
                second_name: str = None, third_name: str = None, staff: str = None) -> DatabaseResponse:
    # Проверяем, существует ли уже такой логин
    db_user_check = get_user_by_login(db, login)
    if db_user_check.status == DatabaseStatus.OK:
        return DatabaseResponse(DatabaseStatus.USER_ALREADY_EXISTS)

    db_user = User(
        login=login,
        password=password,  # Не забудьте про хэширование здесь!
        nickname=nickname,
        name=name,
        second_name=second_name,
        third_name=third_name,
        settings_id=settings_id,
        staff=staff
    )
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return DatabaseResponse(DatabaseStatus.OK, body={"user": db_user})


def update_user(db: Session, user_id: uuid.UUID, update_data: dict) -> DatabaseResponse:
    db_response = get_user_by_id(db, user_id)
    if db_response.status != DatabaseStatus.OK:
        return DatabaseResponse(DatabaseStatus.USER_NOT_FOUND)

    db_user = db_response.body["user"]
    for key, value in update_data.items():
        setattr(db_user, key, value)
    db.commit()
    db.refresh(db_user)
    return DatabaseResponse(DatabaseStatus.OK, body={"user": db_user})


def delete_user(db: Session, user_id: uuid.UUID) -> DatabaseResponse:
    db_response = get_user_by_id(db, user_id)
    if db_response.status != DatabaseStatus.OK:
        return DatabaseResponse(DatabaseStatus.USER_NOT_FOUND)

    db_user = db_response.body["user"]
    db.delete(db_user)
    db.commit()
    return DatabaseResponse(DatabaseStatus.OK)