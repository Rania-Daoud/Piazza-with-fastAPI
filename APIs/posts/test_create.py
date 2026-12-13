from datetime import datetime
from fastapi.testclient import TestClient
from utils.test_utils import app, test_db


def test_post_creation_auth_failure(test_db):
    client = TestClient(app())

    CREATE_POST = {
        "author": "Olga",
        "title": "post title",
        "message": "post message",
        "topics": "topics",
        "creation_timestamp": str(datetime.now()),
        "expiry_timestamp": str(datetime(2027, 12, 14)),
        "status": "Active",
    }

    post = client.post("/posts/create", json=CREATE_POST)
    assert post.status_code == 405
    assert "Method Not Allowed" in str(post.json())
