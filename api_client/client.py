import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry

BASE_URL = "https://jsonplaceholder.typicode.com"

class APIClient:
    def __init__(self):
        self.base_url = BASE_URL
        self.session = requests.Session()
        self.session.headers.update({
            "Content-Type": "application/json"
        })

    def get(self, endpoint):
        response = self.session.get(f"{self.base_url}{endpoint}", timeout=10)
        return response

    def post(self, endpoint, body):
        response = self.session.post(f"{self.base_url}{endpoint}", json=body, timeout=10)
        return response

    def delete(self, endpoint):
        response = self.session.delete(f"{self.base_url}{endpoint}", timeout=10)
        return response
    
