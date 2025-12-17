def test_modify_note(client_with_filled_db):
    client, test_db = client_with_filled_db
    
    response = client.put("/notes/0", json={'title': 'new_title', 'content': 'new_content'})

    assert response.status_code == 200

    data = response.json()
    assert data['id'] == 0
    assert data['title'] == 'new_title'
    assert data['content'] == 'new_content'

    assert len(test_db.notes) == 2
    assert test_db.notes[0].id == 0
    assert test_db.notes[0].title == 'new_title'
    assert test_db.notes[0].content == 'new_content'


def test_modify_note_not_found(client_with_filled_db):
    client, test_db = client_with_filled_db

    response = client.put("/notes/999", json={'title': 'new_title', 'content': 'new_content'})

    assert response.status_code == 404
    assert response.json()['detail'] == 'Note not found.'