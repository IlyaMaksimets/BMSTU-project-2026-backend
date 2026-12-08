import uuid
from sqlalchemy.orm import Session
from sqlalchemy import select
from db.models.arrow import Arrow
from enums import DatabaseResponse, DatabaseStatus


def get_arrows_by_element(db: Session, element_id: uuid.UUID) -> DatabaseResponse:
    stmt = select(Arrow).where(Arrow.element_id == element_id)
    arrows = list(db.scalars(stmt).all())
    if not arrows:
        return DatabaseResponse(DatabaseStatus.NOT_FOUND)
    return DatabaseResponse(DatabaseStatus.OK, body={"arrows": arrows})


def create_arrow(db: Session, element_id: uuid.UUID, type: str, coordinates: list) -> DatabaseResponse:
    db_arrow = Arrow(element_id=element_id, type=type, coordinates=coordinates)
    db.add(db_arrow)
    db.commit()
    db.refresh(db_arrow)
    return DatabaseResponse(DatabaseStatus.OK, body={"arrow": db_arrow})


def update_arrow(db: Session, arrow_id: uuid.UUID, update_data: dict) -> DatabaseResponse:
    stmt = select(Arrow).where(Arrow.id == arrow_id)
    db_arrow = db.scalars(stmt).first()
    if not db_arrow:
        return DatabaseResponse(DatabaseStatus.NOT_FOUND)

    for key, value in update_data.items():
        setattr(db_arrow, key, value)
    db.commit()
    db.refresh(db_arrow)
    return DatabaseResponse(DatabaseStatus.OK, body={"arrow": db_arrow})


def delete_arrow(db: Session, arrow_id: uuid.UUID) -> DatabaseResponse:
    stmt = select(Arrow).where(Arrow.id == arrow_id)
    db_arrow = db.scalars(stmt).first()
    if not db_arrow:
        return DatabaseResponse(DatabaseStatus.NOT_FOUND)

    db.delete(db_arrow)
    db.commit()
    return DatabaseResponse(DatabaseStatus.OK)