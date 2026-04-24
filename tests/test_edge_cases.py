import pytest
import requests
from api_client.client import APIClient

def test_timeout():
    with pytest.raises(requests.exceptions.Timeout):
        requests.get("https://httpbin.org/delay/5", timeout=1)

def test_headers_are_sent():
    client = APIClient()
    client.session.headers.update({
        "Authorization": "Bearer fake-token-123"
    })
    response = requests.get("https://httpbin.org/headers", headers=dict(client.session.headers))
    data = response.json()
    assert "Content-Type" in data["headers"]
    assert "Authorization" in data["headers"]

def test_connection_error():
    client = APIClient()
    with pytest.raises(requests.exceptions.ConnectionError):
        client.get("https://this-url-does-not-exist-at-all.com/posts")