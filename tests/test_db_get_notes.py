from requests import Response
import pytest

@pytest.mark.parametrize("note_id", [0, 1])
def test_get_note(client_with_filled_db, note_id):
    client, test_db = client_with_filled_db

    response: Response = client.get(f"/notes/{note_id}")

    assert response.status_code == 200

    data = response.json()

    assert data['id'] == note_id

@pytest.mark.parametrize("note_id", [999])
def test_get_note_not_found(client_with_filled_db, note_id):
    client, test_db = client_with_filled_db

    response: Response = client.get(f"/notes/{note_id}")

    assert response.status_code == 404
    assert response.json()['detail'] == 'Note not found.'

def test_get_all_notes(client_with_filled_db):
    client, test_db = client_with_filled_db

    response: Response = client.get(f"/notes")
    
    assert response.status_code == 200

    data = response.json()
    assert len(data) == len(test_db.notes)

    for i, note in enumerate(test_db.notes):
        assert data[i]['id'] == note.id
        assert data[i]['title'] == note.title
        assert data[i]['content'] == note.content