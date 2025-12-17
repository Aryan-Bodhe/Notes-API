from datetime import datetime
from models.Note import Notes
from utils.notes_disk_io import (
    write_notes_to_disk, 
    load_notes_from_disk,
)
import pytest

def test_write_notes_to_disk(client_with_filled_db, tmp_path, monkeypatch):
    _, test_notes = client_with_filled_db

    test_dir = tmp_path / "data"
    test_dir.mkdir()
    test_file = test_dir / "notes_db.json"
    
    monkeypatch.setattr("utils.notes_disk_io.NOTES_SAVE_DIR", str(test_dir))
    monkeypatch.setattr("utils.notes_disk_io.NOTES_SAVE_FILE", str(test_file))

    write_notes_to_disk(test_notes)

    assert test_file.exists()
    assert test_file.read_text() == test_notes.model_dump_json()


def test_load_notes_from_disk(client_with_filled_db, tmp_path, monkeypatch):
    _, test_notes = client_with_filled_db

    test_dir = tmp_path / "data"
    test_dir.mkdir()
    test_file = test_dir / "notes_db.json"
    
    monkeypatch.setattr("utils.notes_disk_io.NOTES_SAVE_DIR", str(test_dir))
    monkeypatch.setattr("utils.notes_disk_io.NOTES_SAVE_FILE", str(test_file))

    test_file.write_text(test_notes.model_dump_json())

    assert load_notes_from_disk() == test_notes


def test_load_notes_from_disk_corrupted(client_with_filled_db, tmp_path, monkeypatch):
    _, test_notes = client_with_filled_db

    test_dir = tmp_path / "data"
    test_dir.mkdir()
    test_file = test_dir / "notes_db.json"

    
    monkeypatch.setattr("utils.notes_disk_io.NOTES_SAVE_DIR", str(test_dir))
    monkeypatch.setattr("utils.notes_disk_io.NOTES_SAVE_FILE", str(test_file))


    test_file.write_text(r"This is: an {obviously}} corrupted JSON.")

    loaded = load_notes_from_disk()

    assert isinstance(loaded, Notes)
    assert loaded.notes == []
    assert loaded.id_counter == 0

    # check corrupted file created
    corrupted_files = list(test_dir.glob("corrupted_notes_db_*.json"))
    assert not test_file.exists()
    assert len(corrupted_files) == 1