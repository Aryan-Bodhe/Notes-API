from fastapi import APIRouter, status, HTTPException, Depends, BackgroundTasks
from models.Note import Note, NoteCreate, Notes
from services.notes import get_notes_db, get_note_by_id
from utils.notes_disk_io import write_notes_to_disk

router = APIRouter(prefix='/notes', tags=['notes'])

@router.post("/create", status_code=status.HTTP_201_CREATED)
def create_note(note: NoteCreate, db: Notes = Depends(get_notes_db)):
    new_note = Note(id=db.id_counter, title=note.title, content=note.content)
    db.id_counter += 1
    db.notes.append(new_note)
    return new_note

@router.put("/{note_id}", status_code=status.HTTP_200_OK)
def update_note(note_id: int, new_note: NoteCreate, db: Notes = Depends(get_notes_db)):
    note = get_note_by_id(note_id, db)

    if not note:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Note not found.")

    note.title = new_note.title
    note.content = new_note.content

    return note

@router.delete("/{note_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_note(note_id: int, db: Notes = Depends(get_notes_db)):    
    note = get_note_by_id(note_id, db)

    if not note:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Note not found.")

    db.notes.remove(note)

@router.get("/{note_id}", response_model=Note, status_code=status.HTTP_200_OK)
def get_note(note_id: int, db: Notes = Depends(get_notes_db)):
    note = get_note_by_id(note_id, db)

    if not note:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Note not found.")
    
    return note

@router.get("/", response_model=list[Note], status_code=status.HTTP_200_OK)
def get_all_notes(db: Notes = Depends(get_notes_db)):
    return db.notes

@router.post("/save", status_code=status.HTTP_200_OK)
def save_notes(bg_tasks: BackgroundTasks, db: Notes = Depends(get_notes_db)):
    try:
        bg_tasks.add_task(write_notes_to_disk, db)
    except Exception:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail="Notes save failed.")
    
    return {"message": "Save scheduled."}