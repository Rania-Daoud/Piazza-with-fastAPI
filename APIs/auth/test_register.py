from fastapi.testclient import TestClient
import pytest
from test_utils import app, test_db


def test_registration_login_and_profile(test_db):
    client = TestClient(app())

    USER_OLGA = {
        "name": "Olga",
        "email_address": "olga@example.com",
        "password": "secret123",
    }

    USER_NICK = {
        "name": "Nick",
        "email_address": "nick@example.com",
        "password": "secret456",
    }

    USER_MARY = {
        "name": "Mary",
        "email_address": "mary@example.com",
        "password": "secret789",
    }

    USER_NESTOR = {
        "name": "Nestor",
        "email_address": "nestor@example.com",
        "password": "secret901",
    }

    registered_olga = client.post("/auth/register", json=USER_OLGA)

    assert registered_olga.status_code == 201
    assert set(registered_olga.json()) == {
        "id",
        "name",
        "email_address",
        "hashed_password",
    }

    registered_nick = client.post("/auth/register", json=USER_NICK)
    assert registered_nick.status_code == 201
    assert set(registered_nick.json()) == {
        "id",
        "name",
        "email_address",
        "hashed_password",
    }

    registered_mary = client.post("/auth/register", json=USER_MARY)
    assert registered_mary.status_code == 201
    assert set(registered_mary.json()) == {
        "id",
        "name",
        "email_address",
        "hashed_password",
    }

    registered_nestor = client.post("/auth/register", json=USER_NESTOR)
    assert registered_nestor.status_code == 201
    assert set(registered_nestor.json()) == {
        "id",
        "name",
        "email_address",
        "hashed_password",
    }
