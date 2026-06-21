import pytest
from tests.api_client import APIClient
from tests.schema_validator import validate_schema, POST_SCHEMA


@pytest.fixture
def client():
    return APIClient()


class TestPostsCRUD:

    # ── GET ───────────────────────────────────────────────────────────────────

    def test_get_all_posts_returns_200(self, client):
        r = client.get("/posts")
        assert r.status_code == 200
        client.assert_response_time()

    def test_get_all_posts_returns_list(self, client):
        r = client.get("/posts")
        data = r.json()
        assert isinstance(data, list)
        assert len(data) == 100, f"Expected 100 posts, got {len(data)}"

    def test_get_single_post_returns_200(self, client):
        r = client.get("/posts/1")
        assert r.status_code == 200
        client.assert_response_time()

    def test_get_single_post_schema(self, client):
        r = client.get("/posts/1")
        data = r.json()
        validate_schema(data, POST_SCHEMA["required"], POST_SCHEMA["types"])

    def test_get_post_correct_id(self, client):
        r = client.get("/posts/5")
        assert r.json()["id"] == 5

    def test_get_nonexistent_post_returns_404(self, client):
        r = client.get("/posts/9999")
        assert r.status_code == 404

    @pytest.mark.parametrize("post_id", [1, 10, 50, 100])
    def test_get_multiple_posts_boundary(self, client, post_id):
        r = client.get(f"/posts/{post_id}")
        assert r.status_code == 200
        assert r.json()["id"] == post_id

    # ── POST ──────────────────────────────────────────────────────────────────

    def test_create_post_returns_201(self, client):
        payload = {"title": "Test Post", "body": "Test body content", "userId": 1}
        r = client.post("/posts", payload)
        assert r.status_code == 201
        client.assert_response_time()

    def test_create_post_response_contains_id(self, client):
        payload = {"title": "New Post", "body": "Body text", "userId": 1}
        r = client.post("/posts", payload)
        data = r.json()
        assert "id" in data
        assert isinstance(data["id"], int)

    def test_create_post_reflects_input(self, client):
        payload = {"title": "My Title", "body": "My Body", "userId": 2}
        r = client.post("/posts", payload)
        data = r.json()
        assert data["title"] == payload["title"]
        assert data["body"] == payload["body"]
        assert data["userId"] == payload["userId"]

    # ── PUT ───────────────────────────────────────────────────────────────────

    def test_update_post_returns_200(self, client):
        payload = {"id": 1, "title": "Updated Title", "body": "Updated body", "userId": 1}
        r = client.put("/posts/1", payload)
        assert r.status_code == 200

    def test_update_post_reflects_changes(self, client):
        payload = {"id": 1, "title": "Changed Title", "body": "Changed body", "userId": 1}
        r = client.put("/posts/1", payload)
        data = r.json()
        assert data["title"] == "Changed Title"

    # ── PATCH ─────────────────────────────────────────────────────────────────

    def test_patch_post_title(self, client):
        r = client.patch("/posts/1", {"title": "Patched Title"})
        assert r.status_code == 200
        assert r.json()["title"] == "Patched Title"

    # ── DELETE ────────────────────────────────────────────────────────────────

    def test_delete_post_returns_200(self, client):
        r = client.delete("/posts/1")
        assert r.status_code == 200

    def test_delete_post_returns_empty_body(self, client):
        r = client.delete("/posts/1")
        assert r.json() == {}
