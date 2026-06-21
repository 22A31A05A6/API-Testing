# API Testing & Validation Suite

REST API test suite built with **Python + Requests + PyTest** against the [JSONPlaceholder](https://jsonplaceholder.typicode.com/) public API.

## 🧪 What's Tested

| Module | Scenarios |
|--------|-----------|
| Posts (CRUD) | GET all/single, POST, PUT, PATCH, DELETE, 404 handling |
| Users | Schema validation, nested address/company fields, email format |
| Comments | Filter by postId, count validation, schema checks |
| Performance | Response-time assertions across all endpoints |

**Total: 40+ automated test cases**

## 🛠️ Tech Stack

- **Requests** — HTTP client
- **PyTest** — test runner with parametrize
- **Schema Validator** — custom key/type validation helper
- **pytest-html** — HTML test reports

## 📁 Project Structure

```
api-testing/
├── conftest.py                  # Base URL + session fixture
├── pytest.ini                   # PyTest config
├── requirements.txt
└── tests/
    ├── api_client.py            # Requests wrapper with timing
    ├── schema_validator.py      # Schema & type validation helpers
    ├── test_posts.py            # CRUD tests for /posts
    ├── test_users.py            # Tests for /users
    ├── test_comments.py         # Tests for /comments
    └── test_performance.py      # Response-time assertions
```

## 🚀 Setup & Run

```bash
pip install -r requirements.txt

# Run all tests
pytest

# Run only performance tests
pytest -m performance

# Run a specific file
pytest tests/test_posts.py
```

HTML report saved to `reports/report.html`.
