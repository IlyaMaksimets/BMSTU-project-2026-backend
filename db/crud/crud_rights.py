import uuid
from sqlalchemy.orm import Session
from sqlalchemy import select
from db.models.rights import Rights
from enums import DatabaseResponse, DatabaseStatus


def get_rights_by_user_and_project(db: Session, user_id: uuid.UUID, project_id: uuid.UUID) -> DatabaseResponse:
    stmt = select(Rights).where(Rights.user_id == user_id, Rights.project_id == project_id)
    db_rights = db.scalars(stmt).first()
    if not db_rights:
        return DatabaseResponse(DatabaseStatus.NOT_FOUND)
    return DatabaseResponse(DatabaseStatus.OK, body={"rights": db_rights})


def get_rights_by_project(db: Session, project_id: uuid.UUID) -> DatabaseResponse:
    stmt = select(Rights).where(Rights.project_id == project_id)
    rights_list = list(db.scalars(stmt).all())
    if not rights_list:
        return DatabaseResponse(DatabaseStatus.NOT_FOUND)
    return DatabaseResponse(DatabaseStatus.OK, body={"rights": rights_list})


def create_rights(db: Session, project_id: uuid.UUID, user_id: uuid.UUID, **kwargs) -> DatabaseResponse:
    db_rights = Rights(project_id=project_id, user_id=user_id, **kwargs)
    db.add(db_rights)
    db.commit()
    db.refresh(db_rights)
    return DatabaseResponse(DatabaseStatus.OK, body={"rights": db_rights})


def update_rights(db: Session, rights_id: uuid.UUID, update_data: dict) -> DatabaseResponse:
    stmt = select(Rights).where(Rights.id == rights_id)
    db_rights = db.scalars(stmt).first()
    if not db_rights:
        return DatabaseResponse(DatabaseStatus.NOT_FOUND)

    for key, value in update_data.items():
        setattr(db_rights, key, value)
    db.commit()
    db.refresh(db_rights)
    return DatabaseResponse(DatabaseStatus.OK, body={"rights": db_rights})


def delete_rights(db: Session, rights_id: uuid.UUID) -> DatabaseResponse:
    stmt = select(Rights).where(Rights.id == rights_id)
    db_rights = db.scalars(stmt).first()
    if not db_rights:
        return DatabaseResponse(DatabaseStatus.NOT_FOUND)

    db.delete(db_rights)
    db.commit()
    return DatabaseResponse(DatabaseStatus.OK)