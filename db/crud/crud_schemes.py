import uuid
from sqlalchemy.orm import Session
from sqlalchemy import select
from db.models.scheme import Scheme
from enums import DatabaseResponse, DatabaseStatus


def get_schemes_by_project(db: Session, project_id: uuid.UUID) -> DatabaseResponse:
    stmt = select(Scheme).where(Scheme.project_id == project_id)
    schemes = list(db.scalars(stmt).all())
    if not schemes:
        return DatabaseResponse(DatabaseStatus.NOT_FOUND)
    return DatabaseResponse(DatabaseStatus.OK, body={"schemes": schemes})


def get_scheme_by_id(db: Session, scheme_id: uuid.UUID) -> DatabaseResponse:
    stmt = select(Scheme).where(Scheme.id == scheme_id)
    db_scheme = db.scalars(stmt).first()
    if not db_scheme:
        return DatabaseResponse(DatabaseStatus.NOT_FOUND)
    return DatabaseResponse(DatabaseStatus.OK, body={"scheme": db_scheme})


def get_latest_scheme_by_project(db: Session, project_id: uuid.UUID) -> DatabaseResponse:
    stmt = select(Scheme).where(Scheme.project_id == project_id).order_by(Scheme.version.desc())
    db_scheme = db.scalars(stmt).first()
    if not db_scheme:
        return DatabaseResponse(DatabaseStatus.NOT_FOUND)
    return DatabaseResponse(DatabaseStatus.OK, body={"scheme": db_scheme})


def create_scheme(db: Session, project_id: uuid.UUID, version: int) -> DatabaseResponse:
    db_scheme = Scheme(project_id=project_id, version=version)
    db.add(db_scheme)
    db.commit()
    db.refresh(db_scheme)
    return DatabaseResponse(DatabaseStatus.OK, body={"scheme": db_scheme})


def delete_scheme(db: Session, scheme_id: uuid.UUID) -> DatabaseResponse:
    db_resp = get_scheme_by_id(db, scheme_id)
    if db_resp.status != DatabaseStatus.OK:
        return DatabaseResponse(DatabaseStatus.NOT_FOUND)

    db.delete(db_resp.body["scheme"])
    db.commit()
    return DatabaseResponse(DatabaseStatus.OK)