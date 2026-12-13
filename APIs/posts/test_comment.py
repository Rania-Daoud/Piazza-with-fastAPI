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


def test_post_comments_success(test_db):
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

    # Nick comments on Mary’s post
    access_token = create_access_token({"sub": "Nick@example.com"})
    headers = {"Authorization": f"Bearer {access_token}"}

    client.post(
        "/posts/1/comments/",
        json={"content": "this is a comment from Nick "},
        headers=headers,
    )

    client.post(
        "/posts/1/comments/",
        json={"content": "this is another comment from Nick "},
        headers=headers,
    )
    # Olga comments Mary’s post
    access_token = create_access_token({"sub": "Olga@example.com"})
    headers = {"Authorization": f"Bearer {access_token}"}

    client.post(
        "/posts/1/comments",
        json={"content": "this is a comment from Olga "},
        headers=headers,
    )

    client.post(
        "/posts/1/comments",
        json={"content": "this is another comment from Olga "},
        headers=headers,
    )

    # make sure we exactly have two comments
    post = client.get(
        "/posts/1/",
        headers=headers,
    )
    post = from_json(post.read())
    assert post["likes"] == 0
    assert post["dislikes"] == 0
    assert post["comments"][0]["content"] == "this is a comment from Nick "
    assert post["comments"][1]["content"] == "this is another comment from Nick "
    assert post["comments"][2]["content"] == "this is a comment from Olga "
    assert post["comments"][3]["content"] == "this is another comment from Olga "
