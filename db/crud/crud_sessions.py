import uuid
from datetime import datetime
from sqlalchemy.orm import Session
from sqlalchemy import select
from db.models.session import Session as UserSession
from enums import DatabaseResponse, DatabaseStatus


def get_session_by_id(db: Session, session_id: uuid.UUID) -> DatabaseResponse:
    stmt = select(UserSession).where(UserSession.id == session_id)
    db_session = db.scalars(stmt).first()
    if not db_session:
        return DatabaseResponse(DatabaseStatus.NOT_FOUND)
    return DatabaseResponse(DatabaseStatus.OK, body={"session": db_session})


def get_sessions_by_user(db: Session, user_id: uuid.UUID) -> DatabaseResponse:
    stmt = select(UserSession).where(UserSession.user_id == user_id)
    sessions = list(db.scalars(stmt).all())
    if not sessions:
        return DatabaseResponse(DatabaseStatus.NOT_FOUND)
    return DatabaseResponse(DatabaseStatus.OK, body={"sessions": sessions})


def create_session(db: Session, user_id: uuid.UUID, expires_at: datetime) -> DatabaseResponse:
    db_session = UserSession(user_id=user_id, expires_at=expires_at)
    db.add(db_session)
    db.commit()
    db.refresh(db_session)
    return DatabaseResponse(DatabaseStatus.OK, body={"session": db_session})


def delete_session(db: Session, session_id: uuid.UUID) -> DatabaseResponse:
    db_resp = get_session_by_id(db, session_id)
    if db_resp.status != DatabaseStatus.OK:
        return DatabaseResponse(DatabaseStatus.NOT_FOUND)

    db.delete(db_resp.body["session"])
    db.commit()
    return DatabaseResponse(DatabaseStatus.OK)


def delete_expired_sessions(db: Session) -> DatabaseResponse:
    now = datetime.utcnow()
    stmt = select(UserSession).where(UserSession.expires_at < now)
    expired = db.scalars(stmt).all()

    if not expired:
        return DatabaseResponse(DatabaseStatus.OK)  # Или NOT_FOUND, по желанию

    for session in expired:
        db.delete(session)
    db.commit()
    return DatabaseResponse(DatabaseStatus.OK)