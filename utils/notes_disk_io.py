import os
from models.Note import Notes
from datetime import datetime

NOTES_SAVE_DIR = "data/" 
NOTES_SAVE_FILE = "data/notes_db.json"


def write_notes_to_disk(notes: Notes):
    os.makedirs(NOTES_SAVE_DIR, exist_ok=True)
    with open(NOTES_SAVE_FILE, 'w') as file:
        file.write(notes.model_dump_json())
    print("[NOTES] Notes writing complete.")


def load_notes_from_disk():
    notes = Notes()
    if not os.path.exists(NOTES_SAVE_FILE):
        return notes

    with open(NOTES_SAVE_FILE, 'r') as file:
        data = file.read()

    if data is None or data == '':
        return notes

    try:
        validated = notes.model_validate_json(data)
    except Exception:
        corrupted_filename = os.path.join(
            NOTES_SAVE_DIR,
            f"corrupted_notes_db_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
        )
        os.rename(NOTES_SAVE_FILE, corrupted_filename)
        print("Notes reading failed due to corrupted db. Returning clean db.")
        return notes
    
    print("[NOTES] Notes loading complete.")
    return validated
