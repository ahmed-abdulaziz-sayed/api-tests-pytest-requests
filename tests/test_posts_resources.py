"""Read-only contract checks for the other JSONPlaceholder resources."""

from __future__ import annotations

import jsonschema
import pytest

import schemas
from clients.posts_client import PostsClient


@pytest.mark.smoke
@pytest.mark.positive
def test_comment_matches_schema(posts: PostsClient):
    r = posts.get("/comments/1")
    assert r.status_code == 200
    jsonschema.validate(r.json(), schemas.COMMENT)


@pytest.mark.positive
def test_comments_for_a_post(posts: PostsClient):
    r = posts.get("/comments", postId=1)
    assert r.status_code == 200
    assert len(r.json()) == 5
    assert all(c["postId"] == 1 for c in r.json())


@pytest.mark.positive
def test_album_matches_schema(posts: PostsClient):
    r = posts.get("/albums/1")
    assert r.status_code == 200
    jsonschema.validate(r.json(), schemas.ALBUM)


@pytest.mark.positive
def test_photos_of_an_album(posts: PostsClient):
    r = posts.get("/albums/1/photos")
    assert r.status_code == 200
    assert len(r.json()) == 50
    for photo in r.json():
        jsonschema.validate(photo, schemas.PHOTO)
        assert photo["albumId"] == 1


@pytest.mark.positive
def test_photo_matches_schema(posts: PostsClient):
    r = posts.get("/photos/1")
    assert r.status_code == 200
    jsonschema.validate(r.json(), schemas.PHOTO)
    assert r.json()["url"].startswith("https://")


@pytest.mark.positive
def test_todo_matches_schema(posts: PostsClient):
    r = posts.get("/todos/1")
    assert r.status_code == 200
    jsonschema.validate(r.json(), schemas.TODO)


@pytest.mark.positive
@pytest.mark.parametrize("user_id", [1, 5])
def test_todos_for_a_user(posts: PostsClient, user_id: int):
    r = posts.get("/todos", userId=user_id)
    assert r.status_code == 200
    assert len(r.json()) == 20
    assert all(t["userId"] == user_id for t in r.json())


@pytest.mark.positive
def test_user_has_nested_address_and_company(posts: PostsClient):
    r = posts.get("/users/1")
    assert r.status_code == 200
    jsonschema.validate(r.json(), schemas.USER_DETAIL)


@pytest.mark.positive
def test_users_list_has_ten_users(posts: PostsClient):
    r = posts.get("/users")
    assert r.status_code == 200
    assert len(r.json()) == 10


@pytest.mark.positive
def test_albums_of_a_user(posts: PostsClient):
    r = posts.get("/users/1/albums")
    assert r.status_code == 200
    assert len(r.json()) == 10
    assert all(album["userId"] == 1 for album in r.json())


@pytest.mark.positive
def test_combining_two_filters(posts: PostsClient):
    """Two query parameters at once narrow the result to a single resource."""
    r = posts.get("/posts", userId=1, id=1)
    assert r.status_code == 200
    assert len(r.json()) == 1
    assert r.json()[0]["id"] == 1


@pytest.mark.negative
@pytest.mark.parametrize("user_id", [0, 9999], ids=["zero", "unknown"])
def test_missing_user_returns_404(posts: PostsClient, user_id: int):
    assert posts.get(f"/users/{user_id}").status_code == 404


@pytest.mark.negative
def test_missing_album_returns_404(posts: PostsClient):
    assert posts.get("/albums/9999").status_code == 404


@pytest.mark.positive
def test_responses_are_json(posts: PostsClient):
    for path in ("/posts/1", "/users/1", "/todos/1", "/comments/1"):
        assert posts.get(path).headers["Content-Type"].startswith("application/json")


@pytest.mark.negative
def test_not_found_body_is_empty_object(posts: PostsClient):
    """JSONPlaceholder answers a missing resource with 404 and an empty JSON object."""
    r = posts.get("/posts/99999")
    assert r.status_code == 404
    assert r.json() == {}
