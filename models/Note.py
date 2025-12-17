from pydantic import BaseModel
from typing import Optional

class Note(BaseModel):
    id: Optional[int]
    title: str
    content: str

class NoteCreate(BaseModel):
    title: str = "Untitled"
    content: str

class Notes(BaseModel):
    notes: list[Note] = []
    id_counter: int = 0