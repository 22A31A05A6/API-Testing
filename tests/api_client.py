import requests
import time

BASE_URL = "https://jsonplaceholder.typicode.com"

RESPONSE_TIME_LIMIT = 2.0  # seconds


class APIClient:
    """Thin wrapper around requests to track response times and add assertions."""

    def __init__(self, base_url: str = BASE_URL):
        self.base_url = base_url
        self.session = requests.Session()
        self.session.headers.update({"Content-Type": "application/json"})
        self.last_response_time = None

    def get(self, endpoint: str, params: dict = None):
        start = time.time()
        response = self.session.get(f"{self.base_url}{endpoint}", params=params)
        self.last_response_time = time.time() - start
        return response

    def post(self, endpoint: str, payload: dict):
        start = time.time()
        response = self.session.post(f"{self.base_url}{endpoint}", json=payload)
        self.last_response_time = time.time() - start
        return response

    def put(self, endpoint: str, payload: dict):
        start = time.time()
        response = self.session.put(f"{self.base_url}{endpoint}", json=payload)
        self.last_response_time = time.time() - start
        return response

    def patch(self, endpoint: str, payload: dict):
        start = time.time()
        response = self.session.patch(f"{self.base_url}{endpoint}", json=payload)
        self.last_response_time = time.time() - start
        return response

    def delete(self, endpoint: str):
        start = time.time()
        response = self.session.delete(f"{self.base_url}{endpoint}")
        self.last_response_time = time.time() - start
        return response

    def assert_response_time(self, limit: float = RESPONSE_TIME_LIMIT):
        assert self.last_response_time < limit, (
            f"Response time {self.last_response_time:.2f}s exceeded limit {limit}s"
        )
