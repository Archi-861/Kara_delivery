from typing import Dict, List, Optional


from app.domain.models.dish import Dish
from app.repositories.interfaces import DishData


class DishDataRepository(DishData):
    def __init__(self) -> None:
        self._dishes: Dict[int, Dish] = {}
        self._id_counter: int = 1


    def get_by_id(self, dish_id: int) -> Optional[Dish]:
        return self._dishes.get(dish_id)


    def add_dish(self, dish: Dish) -> Dish:
        dish.id = self._id_counter
        self._id_counter += 1
        self._dishes[dish.id] = dish
        return dish


    def update(self, dish: Dish) -> Dish:
        if dish.id not in self._dishes:
            raise ValueError(f'Dish {dish.id} does not exist')
        self._dishes[dish.id] = dish
        return dish


    def delete(self, dish_id: int) -> None:
        self._dishes.pop(dish_id, None)


    def list_all(self) -> List[Dish]:
        return list(self._dishes.values())