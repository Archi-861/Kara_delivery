from typing import List


from app.domain.models.dish import Dish
from app.repositories.interfaces import DishData


class MenuService:
    def __init__(self, dish_data: DishData):
        self._dish_data = dish_data


    def add_dish(self, dish: Dish) -> Dish:
        pass


    def update_dish(self, dish: Dish) -> Dish:
        pass


    def delete_dish(self, dish_id: int) -> None:
        pass


    def list_menu(self) -> List[Dish]:
        pass

