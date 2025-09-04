from .base_api import BaseApi

class AuthApi(BaseApi):
    def login(self, email: str, password: str):
        return self.post("/login", json={"email": email, "password": password})