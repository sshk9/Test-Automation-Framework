import pytest
from api_client.client import APIClient

@pytest.fixture
def client():
    return APIClient()