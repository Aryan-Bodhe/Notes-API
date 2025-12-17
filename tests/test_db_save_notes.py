import pytest
from unittest.mock import patch
from requests import Response

def test_save_notes(client_with_filled_db):
    client, _ = client_with_filled_db

    with patch("services.db.write_notes_to_disk") as mock_write:
        response: Response = client.post("/notes/save")

        assert response.status_code == 200
        assert response.json()['message'] == 'Save scheduled.'

        mock_write.assert_called_once()
