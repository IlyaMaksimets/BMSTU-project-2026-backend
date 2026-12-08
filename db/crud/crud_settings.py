import uuid
from sqlalchemy.orm import Session
from sqlalchemy import select
from db.models.settings import Settings
from enums import DatabaseResponse, DatabaseStatus


def get_settings_by_user_id(db: Session, user_id: uuid.UUID) -> DatabaseResponse:
    stmt = select(Settings).where(Settings.user_id == user_id)
    db_settings = db.scalars(stmt).first()
    if not db_settings:
        return DatabaseResponse(DatabaseStatus.NOT_FOUND)
    return DatabaseResponse(DatabaseStatus.OK, body={"settings": db_settings})


def create_settings(db: Session, user_id: uuid.UUID, theme: str) -> DatabaseResponse:
    db_settings = Settings(user_id=user_id, theme=theme)
    db.add(db_settings)
    db.commit()
    db.refresh(db_settings)
    return DatabaseResponse(DatabaseStatus.OK, body={"settings": db_settings})


def update_settings(db: Session, user_id: uuid.UUID, update_data: dict) -> DatabaseResponse:
    db_resp = get_settings_by_user_id(db, user_id)
    if db_resp.status != DatabaseStatus.OK:
        return DatabaseResponse(DatabaseStatus.NOT_FOUND)

    db_settings = db_resp.body["settings"]
    for key, value in update_data.items():
        setattr(db_settings, key, value)
    db.commit()
    db.refresh(db_settings)
    return DatabaseResponse(DatabaseStatus.OK, body={"settings": db_settings})