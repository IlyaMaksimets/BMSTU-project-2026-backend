import uuid
from sqlalchemy.orm import Session
from sqlalchemy import select
from db.models.comment import Comment
from enums import DatabaseResponse, DatabaseStatus


def get_comments_by_publication(db: Session, publication_id: uuid.UUID) -> DatabaseResponse:
    stmt = select(Comment).where(Comment.publication_id == publication_id)
    comments = list(db.scalars(stmt).all())
    if not comments:
        return DatabaseResponse(DatabaseStatus.NOT_FOUND)
    return DatabaseResponse(DatabaseStatus.OK, body={"comments": comments})


def create_comment(db: Session, publication_id: uuid.UUID, text: str) -> DatabaseResponse:
    db_comment = Comment(publication_id=publication_id, text=text)
    db.add(db_comment)
    db.commit()
    db.refresh(db_comment)
    return DatabaseResponse(DatabaseStatus.OK, body={"comment": db_comment})


def update_comment(db: Session, comment_id: uuid.UUID, update_data: dict) -> DatabaseResponse:
    stmt = select(Comment).where(Comment.id == comment_id)
    db_comment = db.scalars(stmt).first()
    if not db_comment:
        return DatabaseResponse(DatabaseStatus.NOT_FOUND)

    for key, value in update_data.items():
        setattr(db_comment, key, value)
    db.commit()
    db.refresh(db_comment)
    return DatabaseResponse(DatabaseStatus.OK, body={"comment": db_comment})


def delete_comment(db: Session, comment_id: uuid.UUID) -> DatabaseResponse:
    stmt = select(Comment).where(Comment.id == comment_id)
    db_comment = db.scalars(stmt).first()
    if not db_comment:
        return DatabaseResponse(DatabaseStatus.NOT_FOUND)

    db.delete(db_comment)
    db.commit()
    return DatabaseResponse(DatabaseStatus.OK)