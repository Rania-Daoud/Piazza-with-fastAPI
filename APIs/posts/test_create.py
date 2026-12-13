from datetime import datetime, timezone
import os
from fastapi.testclient import TestClient
import jwt
from Authentication.JWT import ALGORITHM, SECRET_KEY, create_access_token
from utils.test_utils import app, test_db


def insert_users(client):

    def user_json(name: str):
        return {
            "name": name,
            "email_address": f"{name}@example.com",
            "password": f"secret{name}",
        }

    [
        client.post("/auth/register", json=user)
        for user in map(user_json, ["Olga", "Nick", "Mary", "Nestor"])
    ]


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

    post = client.post("/posts", json=CREATE_POST)
    assert post.status_code == 401
    assert "Not authenticated" in str(post.json())


def test_post_creation_success(test_db):
    client = TestClient(app())
    insert_users(client)
    CREATE_POST = {
        "title": "string",
        "message": "string",
        "topics": "string",
        "expiry_timestamp": "2026-12-15T10:41:38.322Z",
    }

    access_token = create_access_token({"sub": "Olga@example.com"})
    headers = {"Authorization": f"Bearer {access_token}"}

    post = client.post(
        "/posts",
        json=CREATE_POST,
        headers=headers,
    )
    assert post.status_code == 201
