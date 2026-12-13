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


def test_post_reaction_success(test_db):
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

    reaction = {"type": "LIKE"}

    # Nick likes Mary’s post
    access_token = create_access_token({"sub": "Nick@example.com"})
    headers = {"Authorization": f"Bearer {access_token}"}

    client.put(
        "/posts/1/reaction",
        json=reaction,
        headers=headers,
    )

    # Olga likes Mary’s post
    access_token = create_access_token({"sub": "Olga@example.com"})
    headers = {"Authorization": f"Bearer {access_token}"}

    client.put(
        "/posts/1/reaction",
        json=reaction,
        headers=headers,
    )

    # make sure we exactly have two reactions
    post = client.get(
        "/posts/1/",
        headers=headers,
    )
    post = from_json(post.read())
    assert post["likes"] == 2
    assert post["dislikes"] == 0
    assert post["comments"] == []


def test_reaction_like_dislike(test_db):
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

    # Mary's post disliked
    post = client.get(
        "/posts/1/",
        headers=headers,
    )
    post = from_json(post.read())
    assert post["likes"] == 0
    assert post["dislikes"] == 1
    assert post["comments"] == []

    # nick's post liked
    post = client.get(
        "/posts/2/",
        headers=headers,
    )
    post = from_json(post.read())
    assert post["likes"] == 1
    assert post["dislikes"] == 0
    assert post["comments"] == []


def test_reaction_to_your_post_failure(test_db):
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

    # Mary reacting to her own post
    response = client.put(
        "/posts/1/reaction",
        json={"type": "LIKE"},
        headers=headers,
    )
    assert response.status_code == 403
    assert "Users can't react to their own posts" in str(response.json())
