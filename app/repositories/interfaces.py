from abc import ABC, abstractmethod
from typing import List, Optional


from app.domain.models.user import User
from app.domain.models.dish import Dish
from app.domain.models.order import Order
from app.domain.models.review import Review


class UserData(ABC):

    @abstractmethod
    def get_by_id(self, user_id: int) -> Optional[User]:
        pass

    @abstractmethod
    def get_by_email(self, email: str) -> Optional[User]:
        pass

    @abstractmethod
    def add(self, user: User) -> User:
        pass

    @abstractmethod
    def list_all(self) -> List[User]:
        pass

    @abstractmethod
    def block(self, user_id: int) -> None:
        pass



class DishData(ABC):
    @abstractmethod
    def get_by_id(self, dish_id: int) -> Optional[Dish]:
        pass


    @abstractmethod
    def add(self, dish: Dish) -> Dish:
        pass


    @abstractmethod
    def update(self, dish: Dish) -> Dish:
        pass


    @abstractmethod
    def delete(self, dish_id: int) -> None:
        pass


    @abstractmethod
    def list_all(self) -> List[Dish]:
        pass



class OrderData(ABC):
    @abstractmethod
    def get_by_id(self, order_id: int) -> Optional[Order]:
        pass


    @abstractmethod
    def add(self, order: Order) -> Order:
        pass


    @abstractmethod
    def update(self, order: Order) -> Order:
        pass


    @abstractmethod
    def list_by_user(self, user_id: int) -> List[Order]:
        pass


    @abstractmethod
    def list_by_status(self, status: str) -> List[Order]:
        pass


    @abstractmethod
    def list_all(self) -> List[Order]:
        pass



class ReviewData(ABC):
    @abstractmethod
    def add(self, review: Review) -> Review:
        pass


    @abstractmethod
    def list_for_dish(self, dish_id: int) -> List[Review]:
        pass


    @abstractmethod
    def list_for_user(self, user_id: int) -> List[Review]:
        pass

