from fastapi import FastAPI
from contextlib import asynccontextmanager
from datetime import datetime
from services import db
from utils.notes_disk_io import load_notes_from_disk, write_notes_to_disk
from services.notes import get_notes_db


@asynccontextmanager
async def lifespan(app: FastAPI):
    print("[NOTES] API waking up.")
    loaded_notes_db = load_notes_from_disk()
    notes_db = get_notes_db()
    notes_db.notes.clear()
    notes_db.notes.extend(loaded_notes_db.notes)
    notes_db.id_counter = loaded_notes_db.id_counter

    yield

    notes_db = get_notes_db()
    write_notes_to_disk(notes_db)
    print("[NOTES] API shutting down.")


app = FastAPI(lifespan=lifespan)
app.include_router(db.router)


@app.get("/health")
def health_check():
    return {"status": "running", "server_time": datetime.now().strftime("%d/%m/%Y, %H:%M:%S")}
