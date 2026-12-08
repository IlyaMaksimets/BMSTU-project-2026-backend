import uuid
from sqlalchemy.orm import Session
from sqlalchemy import select
from db.models.table import Table
from enums import DatabaseResponse, DatabaseStatus


def get_tables_by_element(db: Session, element_id: uuid.UUID) -> DatabaseResponse:
    stmt = select(Table).where(Table.element_id == element_id)
    tables = list(db.scalars(stmt).all())
    if not tables:
        return DatabaseResponse(DatabaseStatus.NOT_FOUND)
    return DatabaseResponse(DatabaseStatus.OK, body={"tables": tables})


def create_table(db: Session, element_id: uuid.UUID, tablename: str, coordinates: list,
                 column_quantity: int = 0) -> DatabaseResponse:
    db_table = Table(element_id=element_id, tablename=tablename, coordinates=coordinates,
                     column_quantity=column_quantity)
    db.add(db_table)
    db.commit()
    db.refresh(db_table)
    return DatabaseResponse(DatabaseStatus.OK, body={"table": db_table})


def update_table(db: Session, table_id: uuid.UUID, update_data: dict) -> DatabaseResponse:
    stmt = select(Table).where(Table.id == table_id)
    db_table = db.scalars(stmt).first()
    if not db_table:
        return DatabaseResponse(DatabaseStatus.NOT_FOUND)

    for key, value in update_data.items():
        setattr(db_table, key, value)
    db.commit()
    db.refresh(db_table)
    return DatabaseResponse(DatabaseStatus.OK, body={"table": db_table})


def delete_table(db: Session, table_id: uuid.UUID) -> DatabaseResponse:
    stmt = select(Table).where(Table.id == table_id)
    db_table = db.scalars(stmt).first()
    if not db_table:
        return DatabaseResponse(DatabaseStatus.NOT_FOUND)

    db.delete(db_table)
    db.commit()
    return DatabaseResponse(DatabaseStatus.OK)