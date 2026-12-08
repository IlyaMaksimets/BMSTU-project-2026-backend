import uuid
from sqlalchemy.orm import Session
from sqlalchemy import select
from db.models.element import Element
from enums import DatabaseResponse, DatabaseStatus


def get_elements_by_scheme(db: Session, scheme_id: uuid.UUID) -> DatabaseResponse:
    stmt = select(Element).where(Element.scheme_id == scheme_id)
    elements = list(db.scalars(stmt).all())
    if not elements:
        return DatabaseResponse(DatabaseStatus.NOT_FOUND)
    return DatabaseResponse(DatabaseStatus.OK, body={"elements": elements})


def create_element(db: Session, scheme_id: uuid.UUID) -> DatabaseResponse:
    db_element = Element(scheme_id=scheme_id)
    db.add(db_element)
    db.commit()
    db.refresh(db_element)
    return DatabaseResponse(DatabaseStatus.OK, body={"element": db_element})


def delete_element(db: Session, element_id: uuid.UUID) -> DatabaseResponse:
    stmt = select(Element).where(Element.id == element_id)
    db_element = db.scalars(stmt).first()
    if not db_element:
        return DatabaseResponse(DatabaseStatus.NOT_FOUND)

    db.delete(db_element)
    db.commit()
    return DatabaseResponse(DatabaseStatus.OK)