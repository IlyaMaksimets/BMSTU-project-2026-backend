import uuid
from sqlalchemy.orm import Session
from sqlalchemy import select
from db.models.column import Column
from enums import DatabaseResponse, DatabaseStatus


def get_columns_by_table(db: Session, table_id: uuid.UUID) -> DatabaseResponse:
    stmt = select(Column).where(Column.table_id == table_id)
    columns = list(db.scalars(stmt).all())
    if not columns:
        return DatabaseResponse(DatabaseStatus.NOT_FOUND)
    return DatabaseResponse(DatabaseStatus.OK, body={"columns": columns})


def create_column(db: Session, table_id: uuid.UUID, type: str, column_name: str) -> DatabaseResponse:
    db_column = Column(table_id=table_id, type=type, column_name=column_name)
    db.add(db_column)
    db.commit()
    db.refresh(db_column)
    return DatabaseResponse(DatabaseStatus.OK, body={"column": db_column})


def update_column(db: Session, column_id: uuid.UUID, update_data: dict) -> DatabaseResponse:
    stmt = select(Column).where(Column.id == column_id)
    db_column = db.scalars(stmt).first()
    if not db_column:
        return DatabaseResponse(DatabaseStatus.NOT_FOUND)

    for key, value in update_data.items():
        setattr(db_column, key, value)
    db.commit()
    db.refresh(db_column)
    return DatabaseResponse(DatabaseStatus.OK, body={"column": db_column})


def delete_column(db: Session, column_id: uuid.UUID) -> DatabaseResponse:
    stmt = select(Column).where(Column.id == column_id)
    db_column = db.scalars(stmt).first()
    if not db_column:
        return DatabaseResponse(DatabaseStatus.NOT_FOUND)

    db.delete(db_column)
    db.commit()
    return DatabaseResponse(DatabaseStatus.OK)