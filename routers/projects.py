from uuid import UUID
from fastapi import APIRouter, Depends
from pydantic import BaseModel
from sqlalchemy.orm import Session

from app_dependencies import check_authorized
from db_connection import get_db

router = APIRouter(prefix="/project", tags=["Projects"])


class StatusResponse(BaseModel):
    status: str


class ProjectResponse(BaseModel):
    id: UUID
    name: str
    is_private: bool
    founder_id: UUID


@router.get("", response_model=StatusResponse)
async def project_page(
        db: Session = Depends(get_db),
        _=Depends(check_authorized)
):
    return {"status": "ok"}


@router.get("/new", response_model=StatusResponse)
async def new_project_page(
        db: Session = Depends(get_db),
        _=Depends(check_authorized)
):
    return {"status": "ok"}


@router.get("/{project_id}", response_model=ProjectResponse)
async def existing_project_page(
        project_id: UUID,
        db: Session = Depends(get_db),
        _=Depends(check_authorized)
):

    return {"status": "ok"}