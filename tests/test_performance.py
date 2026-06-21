import pytest
from tests.api_client import APIClient

FAST_LIMIT   = 1.0   # seconds — strict
NORMAL_LIMIT = 2.0   # seconds — standard


@pytest.fixture
def client():
    return APIClient()


class TestPerformance:
    """Response-time assertions across key endpoints."""

    @pytest.mark.parametrize("endpoint", [
        "/posts",
        "/posts/1",
        "/users",
        "/users/1",
        "/comments",
        "/comments/1",
    ])
    def test_endpoint_responds_within_limit(self, client, endpoint):
        client.get(endpoint)
        client.assert_response_time(NORMAL_LIMIT)

    def test_create_post_response_time(self, client):
        client.post("/posts", {"title": "Perf test", "body": "body", "userId": 1})
        client.assert_response_time(NORMAL_LIMIT)

    def test_update_post_response_time(self, client):
        client.put("/posts/1", {"title": "T", "body": "B", "userId": 1})
        client.assert_response_time(NORMAL_LIMIT)

    def test_delete_post_response_time(self, client):
        client.delete("/posts/1")
        client.assert_response_time(NORMAL_LIMIT)
