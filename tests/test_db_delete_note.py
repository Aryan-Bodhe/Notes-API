from requests import Response

def test_delete_note(client_with_filled_db):
    client, test_db = client_with_filled_db

    response: Response = client.delete('/notes/0')

    assert response.status_code == 204

    assert len(test_db.notes) == 1
    assert test_db.notes[0].id == 1


def test_delete_note_not_found(client_with_filled_db):
    client, test_db = client_with_filled_db

    response: Response = client.delete('/notes/999')

    assert response.status_code == 404
