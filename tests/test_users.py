import pytest
from tests.api_client import APIClient
from tests.schema_validator import validate_schema, USER_SCHEMA


@pytest.fixture
def client():
    return APIClient()


class TestUsers:

    def test_get_all_users_returns_200(self, client):
        r = client.get("/users")
        assert r.status_code == 200
        client.assert_response_time()

    def test_get_all_users_count(self, client):
        r = client.get("/users")
        assert len(r.json()) == 10

    def test_get_single_user_schema(self, client):
        r = client.get("/users/1")
        validate_schema(r.json(), USER_SCHEMA["required"], USER_SCHEMA["types"])

    def test_user_has_nested_address(self, client):
        r = client.get("/users/1")
        data = r.json()
        assert "address" in data
        assert "city" in data["address"]
        assert "zipcode" in data["address"]

    def test_user_has_nested_company(self, client):
        r = client.get("/users/1")
        data = r.json()
        assert "company" in data
        assert "name" in data["company"]

    def test_get_nonexistent_user_returns_404(self, client):
        r = client.get("/users/9999")
        assert r.status_code == 404

    def test_user_email_format(self, client):
        """All users should have an @ in their email."""
        r = client.get("/users")
        for user in r.json():
            assert "@" in user["email"], f"Invalid email for user id {user['id']}"

    @pytest.mark.parametrize("user_id", [1, 5, 10])
    def test_user_id_matches_request(self, client, user_id):
        r = client.get(f"/users/{user_id}")
        assert r.json()["id"] == user_id
