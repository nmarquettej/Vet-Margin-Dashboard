from pathlib import Path

from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles

from app.db.models import init_db
from app.main import router

app = FastAPI(title="Whisker Waggin’ Margin Dashboard", version="0.2.0")
app.include_router(router)
app.mount(
    "/static",
    StaticFiles(directory=str(Path(__file__).resolve().parent / "static")),
    name="static",
)


@app.on_event("startup")
def on_startup() -> None:
    init_db()
