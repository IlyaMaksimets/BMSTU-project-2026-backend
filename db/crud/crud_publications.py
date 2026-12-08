import uuid
from sqlalchemy.orm import Session
from sqlalchemy import select
from db.models.publication import Publication
from enums import DatabaseResponse, DatabaseStatus


def get_publications_by_scheme(db: Session, scheme_id: uuid.UUID) -> DatabaseResponse:
    stmt = select(Publication).where(Publication.scheme_id == scheme_id)
    pubs = list(db.scalars(stmt).all())
    if not pubs:
        return DatabaseResponse(DatabaseStatus.NOT_FOUND)
    return DatabaseResponse(DatabaseStatus.OK, body={"publications": pubs})


def create_publication(db: Session, scheme_id: uuid.UUID, description: str = None) -> DatabaseResponse:
    db_pub = Publication(scheme_id=scheme_id, description=description)
    db.add(db_pub)
    db.commit()
    db.refresh(db_pub)
    return DatabaseResponse(DatabaseStatus.OK, body={"publication": db_pub})


def update_publication(db: Session, publication_id: uuid.UUID, update_data: dict) -> DatabaseResponse:
    stmt = select(Publication).where(Publication.id == publication_id)
    db_pub = db.scalars(stmt).first()
    if not db_pub:
        return DatabaseResponse(DatabaseStatus.NOT_FOUND)

    for key, value in update_data.items():
        setattr(db_pub, key, value)
    db.commit()
    db.refresh(db_pub)
    return DatabaseResponse(DatabaseStatus.OK, body={"publication": db_pub})


def delete_publication(db: Session, publication_id: uuid.UUID) -> DatabaseResponse:
    stmt = select(Publication).where(Publication.id == publication_id)
    db_pub = db.scalars(stmt).first()
    if not db_pub:
        return DatabaseResponse(DatabaseStatus.NOT_FOUND)

    db.delete(db_pub)
    db.commit()
    return DatabaseResponse(DatabaseStatus.OK)