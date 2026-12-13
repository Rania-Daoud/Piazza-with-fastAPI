from pydantic_core import from_json

from utils.test_utils import app, test_db
from fastapi.testclient import TestClient
from Authentication.JWT import create_access_token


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


def create_post(user):
    return {
        "title": f"{user} post",
        "message": f"this post is written by {user} for testing",
        "topics": ["Tech"],
        "expiry_timestamp": "2026-12-15T10:41:38.322Z",
    }


def test_most_active_post(test_db):
    client = TestClient(app())
    insert_users(client)

    # Mary creating post
    access_token = create_access_token({"sub": "Mary@example.com"})
    headers = {"Authorization": f"Bearer {access_token}"}
    post = client.post(
        "/posts",
        json=create_post("Mary"),
        headers=headers,
    )

    # Nick creating post
    access_token = create_access_token({"sub": "Nick@example.com"})
    headers = {"Authorization": f"Bearer {access_token}"}
    post = client.post(
        "/posts",
        json=create_post("Nick"),
        headers=headers,
    )

    # reactions
    like_reaction = {"type": "LIKE"}
    dislike_reaction = {"type": "DISLIKE"}

    # Nestor access
    access_token = create_access_token({"sub": "Nestor@example.com"})
    headers = {"Authorization": f"Bearer {access_token}"}

    # Nestor likes Nick’s post
    client.put(
        "/posts/2/reaction",
        json=like_reaction,
        headers=headers,
    )

    # Nestor dislikes Mary’s post
    client.put(
        "/posts/1/reaction",
        json=dislike_reaction,
        headers=headers,
    )

    # Olga likes Mary's Post
    access_token = create_access_token({"sub": "Olga@example.com"})
    headers = {"Authorization": f"Bearer {access_token}"}

    # Nestor likes Nick’s post
    client.put(
        "/posts/2/reaction",
        json=like_reaction,
        headers=headers,
    )

    # Mary's post is the most active
    post = client.get(
        "/posts/?topic=Tech",
        headers=headers,
    )
    post = from_json(post.read())
    assert post[0]["author"] == "Mary@example.com"
