from fastapi.testclient import TestClient
import pytest
from models.Note import Note, NoteCreate, Notes
from services.notes import get_notes_db
from main import app

@pytest.fixture
def normal_notes():
    return Notes(
        notes=[
            Note(id=0, title="Test Note", content="Testing Notes API."),
            Note(id=1, title="Notes API Test", content="Testing note 123.")
        ]
    )

@pytest.fixture
def empty_notes():
    return Notes(notes=[])

@pytest.fixture
def weird_notes():
    return Notes(
        notes=[
            Note(id=0, title="", content=""),
            Note(id=1, title="1380", content="37932")
        ]
    )


@pytest.fixture
def client_with_db():
    test_db = Notes()
    app.dependency_overrides[get_notes_db] = lambda: test_db
    client = TestClient(app)

    yield client, test_db

    app.dependency_overrides.clear()


@pytest.fixture
def client_with_filled_db():
    '''
    Returns client and test_db with 2 Note instances.
    '''
    test_db = Notes(
        notes=[
            Note(id=0, title="Note1", content="Content1"),
            Note(id=1, title="Note2", content="Content2")
        ],
        id_counter=2
    )
    app.dependency_overrides[get_notes_db] = lambda: test_db
    client = TestClient(app)

    yield client, test_db

    app.dependency_overrides.clear()