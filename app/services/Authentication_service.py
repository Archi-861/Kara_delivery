from typing import Optional


from app.domain.models.user import User
from app.repositories.interfaces import UserData


class Authentication:
    def __init__(self, user_data: UserData):
        self._user_data = user_data


    def register_user(self, email: str, password: str) -> User:
        pass


    def authenticate(self, email: str, password: str) -> Optional[User]:
        pass


    def create_admin(self, email: str, password: str) -> User:
        pass
