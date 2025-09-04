from .base_api import BaseApi

class UserApi(BaseApi):
    def list_users(self, page: int = 1):
        return self.get(f"/users?page={page}")