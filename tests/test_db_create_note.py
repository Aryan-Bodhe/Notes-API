def test_create_note(client_with_db):
    client, test_db = client_with_db
    response = client.post(
        url="/notes/create",
        json={"title": "Test", "content":"Hello"}
    )

    assert response.status_code == 201
    
    data = response.json()

    assert data['title'] == "Test"
    assert data['content'] == "Hello"
    assert data['id'] == 0

    assert test_db.id_counter == 1
    assert len(test_db.notes) == 1
    assert test_db.notes[0].id == 0


def test_create_note_default(client_with_db):
    client, test_db = client_with_db

    response = client.post("/notes/create", json={"content": "Hello"})

    data = response.json()

    assert data['id'] == 0
    assert data['title'] == 'Untitled'
    assert data['content'] == 'Hello'

def test_note_creation_increments_id(client_with_db):
    client, test_db = client_with_db

    response1 = client.post("/notes/create", json={'title': 'Test1', "content": "Content1"})
    response2 = client.post("/notes/create", json={'title': 'Test2', "content": "Content2"})

    assert response1.json()['id'] == 0
    assert response2.json()['id'] == 1
    assert test_db.id_counter == 2


def test_create_note_validation_error(client_with_db):
    client, test_db = client_with_db
    response = client.post("/notes/create", json={})
    
    assert response.status_code == 422


