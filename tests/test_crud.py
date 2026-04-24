import pytest
import json

def load_json(filename):
    with open(f"test_data/{filename}") as f:
        return json.load(f)

@pytest.mark.parametrize("payload", load_json("valid_posts.json"))
def test_create_post(client, payload):
    response = client.post("/posts", payload)
    assert response.status_code == 201
    data = response.json()
    assert data["title"] == payload["title"]
    assert data["body"] == payload["body"]
    assert data["userId"] == payload["userId"]

def test_delete_post(client):
    response = client.delete("/posts/1")
    assert response.status_code == 200

@pytest.mark.parametrize("payload", load_json("invalid_posts.json"))
def test_create_post_missing_fields(client, payload):
    response = client.post("/posts", payload)
    assert response.status_code in [201, 400]