from datetime import datetime
from typing import List


from app.domain.models.order import (Order, PAYMENT_VARIANT)
from app.repositories.interfaces import DishData, OrderData


class OrderService:
    def __init__(self, order_data: OrderData, dish_data: DishData):
        self._order_data = order_data
        self._dish_data = dish_data


    def create_order(
            self,
            user_id: int,
            items: list[tuple[int, int]],
            delivery_address: str,
            customer_name: str,
            customer_phone: str,
            delivery_time: datetime,
            payment_variant: str = PAYMENT_VARIANT,
    ) -> Order:
        pass


    def change_status(self, order_id: int, new_status: str) -> Order:
        pass


    def list_orders_for_user(self, user_id: int) -> List[Order]:
        pass