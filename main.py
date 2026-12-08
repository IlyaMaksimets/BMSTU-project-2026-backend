from fastapi import FastAPI
from config import settings
from db_connection import engine

from routers import auth, pages, profile, projects
from db import *

app = FastAPI(
    title=settings.app_name,
    debug=settings.debug
)

@app.on_event("startup")
def on_startup():
    Base.metadata.create_all(bind=engine)

app.include_router(pages.router)
app.include_router(auth.router)
app.include_router(profile.router)
app.include_router(projects.router)