import pytest
from tests.api_client import APIClient
from tests.schema_validator import validate_schema, COMMENT_SCHEMA


@pytest.fixture
def client():
    return APIClient()


class TestComments:

    def test_get_all_comments_returns_200(self, client):
        r = client.get("/comments")
        assert r.status_code == 200
        client.assert_response_time()

    def test_get_all_comments_count(self, client):
        r = client.get("/comments")
        assert len(r.json()) == 500

    def test_get_comments_by_post_id(self, client):
        """Filter comments for post 1 — should return exactly 5."""
        r = client.get("/comments", params={"postId": 1})
        data = r.json()
        assert len(data) == 5
        for comment in data:
            assert comment["postId"] == 1

    def test_single_comment_schema(self, client):
        r = client.get("/comments/1")
        validate_schema(r.json(), COMMENT_SCHEMA["required"], COMMENT_SCHEMA["types"])

    def test_comment_email_format(self, client):
        """First 20 comments should all have valid email fields."""
        r = client.get("/comments")
        for comment in r.json()[:20]:
            assert "@" in comment["email"], f"Bad email in comment {comment['id']}"

    def test_get_nonexistent_comment_returns_404(self, client):
        r = client.get("/comments/9999")
        assert r.status_code == 404

    @pytest.mark.parametrize("post_id,expected_count", [(1, 5), (2, 5), (3, 5)])
    def test_each_post_has_5_comments(self, client, post_id, expected_count):
        r = client.get("/comments", params={"postId": post_id})
        assert len(r.json()) == expected_count
