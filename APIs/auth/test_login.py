from fastapi.testclient import TestClient
import pytest
from test_utils import app, test_db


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


def test_registration_login_and_profile(test_db):
    client = TestClient(app())
    insert_users(client)

    users = [
        {
            "name": "Olga",
            "email_address": "Olga@example.com",
            "password": "secretOlga",
        },
        {
            "name": "Nick",
            "email_address": "Nick@example.com",
            "password": "secretNick",
        },
        {
            "name": "Mary",
            "email_address": "Mary@example.com",
            "password": "secretMary",
        },
        {
            "name": "Nestor",
            "email_address": "Nestor@example.com",
            "password": "secretNestor",
        },
    ]

    for user in users:
        login_user = client.post("/auth/login", json=user)
        assert login_user.status_code == 200
        assert set(login_user.json()) == {
            "access_token",
            "token_type",
        }
