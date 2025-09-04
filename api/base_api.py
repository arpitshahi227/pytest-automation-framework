import requests

class BaseApi:
    def __init__(self, base_url: str):
        self.base = base_url.rstrip("/")
        self.session = requests.Session()

    def get(self, path: str, **kwargs):
        return self.session.get(f"{self.base}/{path.lstrip('/')}", **kwargs)

    def post(self, path: str, json=None, **kwargs):
        return self.session.post(f"{self.base}/{path.lstrip('/')}", json=json, **kwargs)