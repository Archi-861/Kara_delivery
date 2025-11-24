from typing import Dict, List, Optional


from app.domain.models.user import User
from app.repositories.interfaces import UserData


class UserDataRepository(UserData):
    def __init__(self) -> None:
        self._users: Dict[int, User] = {}
        self._by_email: Dict[str, int] = {}
        self._id_counter: int = 1


    def get_by_id(self, user_id: int) -> Optional[User]:
        return self._users.get(user_id)


    def get_by_email(self, email: str) -> Optional[User]:
        user_id = self._by_email.get(email)
        if user_id is None:
            return None
        return self._users.get(user_id)


    def add(self, user: User) -> User:
        user.id = self._id_counter
        self._id_counter += 1
        self._users[user.id] = user
        self._by_email[user.email] = user.id
        return user


    def list_all(self) -> List[User]:
        return list(self._users.values())


    def block(self, user_id: int) -> None:
        user = self._users.get(user_id)
        if user is not None:
            user.is_blocked = True