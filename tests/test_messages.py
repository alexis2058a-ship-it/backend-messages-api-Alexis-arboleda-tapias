from fastapi.testclient import TestClient
from app.main import app
import uuid

client = TestClient(app)

def test_create_message_success():
    response = client.post(
        "/api/messages/",
        json={
            "message_id": str(uuid.uuid4()),
            "session_id": "session-test",
            "content": "Hola mundo",
            "timestamp": "2026-02-26T20:00:00",
            "sender": "user"
        }
    )

    assert response.status_code == 200
    data = response.json()
    assert data["content"] == "Hola mundo"
    assert data["word_count"] == 2


def test_duplicate_message():
    message_id = str(uuid.uuid4())

    payload = {
        "message_id": message_id,
        "session_id": "session-test",
        "content": "Mensaje duplicado",
        "timestamp": "2026-02-26T20:00:00",
        "sender": "user"
    }

    client.post("/api/messages/", json=payload)
    response = client.post("/api/messages/", json=payload)

    assert response.status_code == 400


def test_get_messages():
    response = client.get("/api/messages/session-test")
    assert response.status_code == 200
    