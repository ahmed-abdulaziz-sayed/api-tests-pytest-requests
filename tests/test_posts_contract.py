from __future__ import annotations

import jsonschema
import pytest

import schemas
from clients.posts_client import PostsClient


@pytest.mark.smoke
@pytest.mark.positive
def test_post_matches_schema(posts: PostsClient):
    r = posts.get("/posts/1")
    assert r.status_code == 200
    assert r.headers["Content-Type"].startswith("application/json")
    jsonschema.validate(r.json(), schemas.POST)


@pytest.mark.positive
def test_posts_list_has_100_items(posts: PostsClient):
    r = posts.get("/posts")
    assert r.status_code == 200
    assert len(r.json()) == 100


@pytest.mark.positive
@pytest.mark.parametrize("user_id", [1, 3, 10])
def test_filter_posts_by_user(posts: PostsClient, user_id: int):
    r = posts.get("/posts", userId=user_id)
    assert r.status_code == 200
    assert r.json() and all(p["userId"] == user_id for p in r.json())


@pytest.mark.positive
def test_comments_of_a_post_match_schema(posts: PostsClient):
    r = posts.get("/posts/1/comments")
    assert r.status_code == 200
    assert len(r.json()) == 5
    for comment in r.json():
        jsonschema.validate(comment, schemas.COMMENT)
        assert comment["postId"] == 1


@pytest.mark.positive
def test_user_matches_schema(posts: PostsClient):
    r = posts.get("/users/1")
    assert r.status_code == 200
    jsonschema.validate(r.json(), schemas.USER)


@pytest.mark.positive
def test_create_post_returns_201_with_new_id(posts: PostsClient):
    payload = {"title": "sample", "body": "sample body", "userId": 1}
    r = posts.post("/posts", payload)
    assert r.status_code == 201
    assert r.json()["title"] == "sample"
    assert "id" in r.json()


@pytest.mark.positive
def test_update_post_echoes_payload(posts: PostsClient):
    payload = {"id": 1, "title": "changed", "body": "changed body", "userId": 1}
    r = posts.put("/posts/1", payload)
    assert r.status_code == 200
    assert r.json() == payload


@pytest.mark.positive
def test_delete_post_returns_200(posts: PostsClient):
    assert posts.delete("/posts/1").status_code == 200


@pytest.mark.negative
@pytest.mark.parametrize("post_id", [0, 101, 99999])
def test_missing_post_returns_404(posts: PostsClient, post_id: int):
    assert posts.get(f"/posts/{post_id}").status_code == 404


@pytest.mark.positive
def test_response_time_is_reasonable(posts: PostsClient):
    assert posts.get("/posts/1").elapsed.total_seconds() < 10
