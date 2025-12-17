from models.Note import Notes

notes = Notes()

def get_notes_db():
    return notes

def get_note_by_id(id: int, db: Notes):
    for note in db.notes:
        if note.id == id:
            return note