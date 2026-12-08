import uuid
from sqlalchemy.orm import Session
from sqlalchemy import select
from db.models.project import Project
from enums import DatabaseResponse, DatabaseStatus


def get_projects_by_owner(db: Session, owner_id: uuid.UUID) -> DatabaseResponse:
    stmt = select(Project).where(Project.founder_id == owner_id)
    projects = list(db.scalars(stmt).all())
    if not projects:
        return DatabaseResponse(DatabaseStatus.NOT_FOUND)
    return DatabaseResponse(DatabaseStatus.OK, body={"projects": projects})


def get_project_by_id(db: Session, project_id: uuid.UUID) -> DatabaseResponse:
    stmt = select(Project).where(Project.id == project_id)
    project = db.scalars(stmt).first()
    if project is None:
        return DatabaseResponse(DatabaseStatus.NOT_FOUND)
    return DatabaseResponse(DatabaseStatus.OK, body={"project": project})


def create_project(db: Session, owner_id: uuid.UUID, name: str, is_private: bool = False) -> DatabaseResponse:
    db_project = Project(founder_id=owner_id, name=name, is_private=is_private)
    db.add(db_project)
    db.commit()
    db.refresh(db_project)
    return DatabaseResponse(DatabaseStatus.OK, body={"project": db_project})


def update_project(db: Session, project_id: uuid.UUID, owner_id: uuid.UUID, update_data: dict) -> DatabaseResponse:
    stmt = select(Project).where(Project.id == project_id, Project.founder_id == owner_id)
    db_project = db.scalars(stmt).first()
    if not db_project:
        return DatabaseResponse(DatabaseStatus.NOT_FOUND)

    for key, value in update_data.items():
        setattr(db_project, key, value)
    db.commit()
    db.refresh(db_project)
    return DatabaseResponse(DatabaseStatus.OK, body={"project": db_project})


def delete_project(db: Session, project_id: uuid.UUID, owner_id: uuid.UUID) -> DatabaseResponse:
    stmt = select(Project).where(Project.id == project_id, Project.founder_id == owner_id)
    db_project = db.scalars(stmt).first()
    if not db_project:
        return DatabaseResponse(DatabaseStatus.NOT_FOUND)

    db.delete(db_project)
    db.commit()
    return DatabaseResponse(DatabaseStatus.OK)