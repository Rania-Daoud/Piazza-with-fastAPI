from datetime import datetime, timedelta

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


def create_post(user, topics=["Sport"]):
    return {
        "title": f"{user} post",
        "message": f"this post is written by {user} for testing",
        "topics": topics,
        "expiry_timestamp": "2026-12-15T10:41:38.322Z",
    }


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

    # Olga
    access_token = create_access_token({"sub": "Olga@example.com"})
    headers = {"Authorization": f"Bearer {access_token}"}

    post = client.post(
        "/posts",
        json=create_post("Olga"),
        headers=headers,
    )
    assert post.status_code == 201

    # Nick
    access_token = create_access_token({"sub": "Nick@example.com"})
    headers = {"Authorization": f"Bearer {access_token}"}

    post = client.post(
        "/posts",
        json=create_post("Nick"),
        headers=headers,
    )
    assert post.status_code == 201

    # Mary

    access_token = create_access_token({"sub": "Mary@example.com"})
    headers = {"Authorization": f"Bearer {access_token}"}

    post = client.post(
        "/posts",
        json=create_post("Mary"),
        headers=headers,
    )
    assert post.status_code == 201

    all_posts = client.get(
        "/posts",
        headers=headers,
    )
    assert len(from_json(all_posts.read())) == 3
    for post in from_json(all_posts.read()):
        assert post["likes"] == 0
        assert post["dislikes"] == 0
        assert post["comments"] == []


def test_create_health_post(test_db):
    client = TestClient(app())
    insert_users(client)

    # Nestor writes a health post
    access_token = create_access_token({"sub": "Nestor@example.com"})
    headers = {"Authorization": f"Bearer {access_token}"}

    post = client.post(
        "/posts",
        json=create_post("Nestor", ["Health"]),
        headers=headers,
    )
    assert post.status_code == 201

    # getting the health posts
    health_post = client.get(
        "/posts/?topic=Health",
        headers=headers,
    )

    post_content = from_json(health_post.read())

    assert health_post.status_code == 200
    assert post_content[0]["message"] == "this post is written by Nestor for testing"
    assert post_content[0]["author"] == "Nestor@example.com"
    assert post_content[0]["topics"] == ["Health"]

    # Mary comments on Nestor live post

    access_token = create_access_token({"sub": "Mary@example.com"})
    headers = {"Authorization": f"Bearer {access_token}"}
    response = client.post(
        "/posts/1/comments",
        json={"content": "this is comment from Mary"},
        headers=headers,
    )

    assert response.status_code == 201

    # getting the health posts with reaction
    health_post = client.get(
        "/posts/?topic=Health",
        headers=headers,
    )

    post_content = from_json(health_post.read())
    assert health_post.status_code == 200
    assert post_content[0]["message"] == "this post is written by Nestor for testing"
    assert post_content[0]["author"] == "Nestor@example.com"
    assert post_content[0]["topics"] == ["Health"]
    assert post_content[0]["comments"][0]["content"] == "this is comment from Mary"


def test_expired_post(test_db):
    client = TestClient(app())
    insert_users(client)

    EXPIRED_POST = {
        "title": "post title",
        "message": "this post is written by Nestor for testing",
        "topics": ["Health"],
        "expiry_timestamp": str(datetime.now() - timedelta(seconds=1)),
    }

    # Nestor writes a health post
    access_token = create_access_token({"sub": "Nestor@example.com"})
    headers = {"Authorization": f"Bearer {access_token}"}

    post = client.post(
        "/posts",
        json=EXPIRED_POST,
        headers=headers,
    )
    assert post.status_code == 201

    # getting the health posts
    health_post = client.get(
        "/posts/?topic=Health",
        headers=headers,
    )

    post_content = from_json(health_post.read())

    assert health_post.status_code == 200
    assert post_content[0]["message"] == "this post is written by Nestor for testing"
    assert post_content[0]["author"] == "Nestor@example.com"
    assert post_content[0]["topics"] == ["Health"]
    assert post_content[0]["status"] == "INACTIVE"

    # Mary comments and reaction on Nestor live post failure

    access_token = create_access_token({"sub": "Mary@example.com"})
    headers = {"Authorization": f"Bearer {access_token}"}
    response = client.post(
        "/posts/1/comments",
        json={"content": "this is comment from Mary"},
        headers=headers,
    )

    assert response.status_code == 409

    response = client.put(
        "/posts/1/reaction",
        json={"type": "DISLIKE"},
        headers=headers,
    )

    assert response.status_code == 409

    # getting the health posts with no comments
    health_post = client.get(
        "/posts/?topic=Health",
        headers=headers,
    )

    post_content = from_json(health_post.read())
    assert health_post.status_code == 200
    assert post_content[0]["message"] == "this post is written by Nestor for testing"
    assert post_content[0]["author"] == "Nestor@example.com"
    assert post_content[0]["topics"] == ["Health"]
    assert post_content[0]["comments"] == []
    assert post_content[0]["dislikes"] == 0
    assert post_content[0]["likes"] == 0
