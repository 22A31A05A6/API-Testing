def validate_schema(data: dict, required_keys: list, types: dict = None):
    """
    Validate that a dict contains all required keys with correct types.

    Args:
        data:          The response dict to validate
        required_keys: List of keys that must be present
        types:         Optional dict of {key: expected_type}

    Raises:
        AssertionError on failure
    """
    for key in required_keys:
        assert key in data, f"Missing key '{key}' in response: {data}"

    if types:
        for key, expected_type in types.items():
            assert isinstance(data[key], expected_type), (
                f"Key '{key}' expected {expected_type.__name__}, "
                f"got {type(data[key]).__name__}"
            )


POST_SCHEMA = {
    "required": ["userId", "id", "title", "body"],
    "types":    {"userId": int, "id": int, "title": str, "body": str},
}

USER_SCHEMA = {
    "required": ["id", "name", "username", "email"],
    "types":    {"id": int, "name": str, "username": str, "email": str},
}

COMMENT_SCHEMA = {
    "required": ["postId", "id", "name", "email", "body"],
    "types":    {"postId": int, "id": int, "name": str, "email": str, "body": str},
}
