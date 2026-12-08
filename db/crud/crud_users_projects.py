import uuid
from sqlalchemy.orm import Session
from sqlalchemy import select
from db.models.user_project import UserProject
from enums import DatabaseResponse, DatabaseStatus


def get_user_projects_by_user(db: Session, users_id: uuid.UUID) -> DatabaseResponse:
    stmt = select(UserProject).where(UserProject.users_id == users_id)
    ups = list(db.scalars(stmt).all())
    if not ups:
        return DatabaseResponse(DatabaseStatus.NOT_FOUND)
    return DatabaseResponse(DatabaseStatus.OK, body={"user_projects": ups})


def get_user_projects_by_project(db: Session, projects_founder_id: uuid.UUID) -> DatabaseResponse:
    stmt = select(UserProject).where(UserProject.projects_founder_id == projects_founder_id)
    ups = list(db.scalars(stmt).all())
    if not ups:
        return DatabaseResponse(DatabaseStatus.NOT_FOUND)
    return DatabaseResponse(DatabaseStatus.OK, body={"user_projects": ups})


def add_user_to_project(db: Session, users_id: uuid.UUID, projects_founder_id: uuid.UUID) -> DatabaseResponse:
    db_up = UserProject(users_id=users_id, projects_founder_id=projects_founder_id)
    db.add(db_up)
    db.commit()
    db.refresh(db_up)
    return DatabaseResponse(DatabaseStatus.OK, body={"user_project": db_up})


def remove_user_from_project(db: Session, users_id: uuid.UUID, projects_founder_id: uuid.UUID) -> DatabaseResponse:
    stmt = select(UserProject).where(
        UserProject.users_id == users_id,
        UserProject.projects_founder_id == projects_founder_id
    )
    db_up = db.scalars(stmt).first()
    if not db_up:
        return DatabaseResponse(DatabaseStatus.NOT_FOUND)

    db.delete(db_up)
    db.commit()
    return DatabaseResponse(DatabaseStatus.OK)