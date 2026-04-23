from jsonschema import validate

POST_SCHEMA = {
    "type": "object",
    "properties": {
        "userId": {"type": "number"},
        "id": {"type": "number"},
        "title": {"type": "string"},
        "body": {"type": "string"}
    },
    "required": ["userId", "id", "title", "body"]
}

def test_get_post_status_code(client):
    response = client.get("/posts/1")
    assert response.status_code == 200

def test_get_post_returns_correct_id(client):
    response = client.get("/posts/1")
    data = response.json()
    assert data["id"] == 1

def test_get_post_has_required_fields(client):
    response = client.get("/posts/1")
    data = response.json()
    assert "userId" in data
    assert "id" in data
    assert "title" in data
    assert "body" in data

def test_get_post_schema(client):
    response = client.get("/posts/1")
    data = response.json()
    validate(instance=data, schema=POST_SCHEMA)

def test_get_nonexistent_post(client):
    response = client.get("/posts/99999")
    assert response.status_code == 404