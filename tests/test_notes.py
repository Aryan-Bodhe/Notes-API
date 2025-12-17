import pytest
from models.Note import Note, NoteCreate, Notes
from services.notes import get_note_by_id, get_notes_db

def test_get_notes_db_is_singleton(normal_notes: Notes):
    db1, db2 = get_notes_db(), get_notes_db()
    assert db1 is db2

@pytest.mark.parametrize("id", [0,1])
def test_get_note_by_id(id: int, normal_notes: Notes):
    assert get_note_by_id(id, normal_notes).id == id
