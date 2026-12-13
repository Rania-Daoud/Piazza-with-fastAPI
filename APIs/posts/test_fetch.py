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


def test_fetching_many_with_reaction_and_comments(test_db):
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

    # Olga creating post
    access_token = create_access_token({"sub": "Olga@example.com"})
    headers = {"Authorization": f"Bearer {access_token}"}
    post = client.post(
        "/posts",
        json=create_post("Olga"),
        headers=headers,
    )

    # reactions
    like_reaction = {"type": "LIKE"}
    dislike_reaction = {"type": "DISLIKE"}

    # Nick likes Mary's post
    access_token = create_access_token({"sub": "Nick@example.com"})
    headers = {"Authorization": f"Bearer {access_token}"}
    client.put(
        "/posts/1/reaction",
        json=like_reaction,
        headers=headers,
    )

    # Nestor dislikes Mary’s post
    access_token = create_access_token({"sub": "Nestor@example.com"})
    headers = {"Authorization": f"Bearer {access_token}"}
    client.put(
        "/posts/1/reaction",
        json=dislike_reaction,
        headers=headers,
    )

    # Olga comments on Mary's post
    access_token = create_access_token({"sub": "Olga@example.com"})
    headers = {"Authorization": f"Bearer {access_token}"}

    client.post(
        "/posts/1/comments/",
        json={"content": "this is a comment from Olga"},
        headers=headers,
    )

    # Mary comments on Olga's post
    access_token = create_access_token({"sub": "Mary@example.com"})
    headers = {"Authorization": f"Bearer {access_token}"}

    client.post(
        "/posts/2/comments/",
        json={"content": "this is a comment from Mary"},
        headers=headers,
    )

    # getting all posts
    posts = client.get(
        "/posts/",
        headers=headers,
    )
    posts_arr = from_json(posts.read())

    # Mary's post stats
    post = posts_arr[0]
    assert post["likes"] == 1
    assert post["dislikes"] == 1
    assert post["comments"][0]["content"] == "this is a comment from Olga"

    # Olga's post stats
    post = posts_arr[1]
    assert post["likes"] == 0
    assert post["dislikes"] == 0
    assert post["comments"][0]["content"] == "this is a comment from Mary"


def test_fetching_expired_posts_none(test_db):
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

    # Olga creating post
    access_token = create_access_token({"sub": "Olga@example.com"})
    headers = {"Authorization": f"Bearer {access_token}"}
    post = client.post(
        "/posts",
        json=create_post("Olga"),
        headers=headers,
    )

    # getting all posts
    posts = client.get(
        "/posts/?status=INACTIVE",
        headers=headers,
    )
    posts_arr = from_json(posts.read())

    assert len(posts_arr) == 0
