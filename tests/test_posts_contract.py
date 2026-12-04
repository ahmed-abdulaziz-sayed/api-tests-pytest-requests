import jsonschema
import pytest
import requests

POST_SCHEMA = {
    "type": "object",
    "required": ["userId", "id", "title", "body"],
    "properties": {
        "userId": {"type": "integer"},
        "id": {"type": "integer"},
        "title": {"type": "string"},
        "body": {"type": "string"},
    },
}


def test_post_matches_schema(posts_url):
    r = requests.get(f"{posts_url}/posts/1", timeout=20)
    assert r.status_code == 200
    jsonschema.validate(r.json(), POST_SCHEMA)


def test_posts_list_has_100_items(posts_url):
    r = requests.get(f"{posts_url}/posts", timeout=20)
    assert r.status_code == 200
    assert len(r.json()) == 100


def test_filter_posts_by_user(posts_url):
    r = requests.get(f"{posts_url}/posts", params={"userId": 3}, timeout=20)
    assert r.status_code == 200
    assert r.json() and all(p["userId"] == 3 for p in r.json())


def test_create_post_returns_201_with_new_id(posts_url):
    payload = {"title": "sample", "body": "sample body", "userId": 1}
    r = requests.post(f"{posts_url}/posts", json=payload, timeout=20)
    assert r.status_code == 201
    assert r.json()["title"] == "sample"
    assert "id" in r.json()


@pytest.mark.parametrize("post_id", [0, 101, 99999])
def test_missing_post_returns_404(posts_url, post_id):
    assert requests.get(f"{posts_url}/posts/{post_id}", timeout=20).status_code == 404
