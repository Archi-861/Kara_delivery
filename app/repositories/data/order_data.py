from typing import Dict, List, Optional


from app.domain.models.order import Order, OrderItem
from app.repositories.interfaces import OrderData


class OrderDataRepository(OrderData):
    def __init__(self):
        self._orders: Dict[int, Order] = {}
        self._order_id_counter: int = 1
        self._order_item_id_counter: int = 1


    def get_by_id(self, order_id: int) -> Optional[Order]:
        return self._orders.get(order_id)


    def add(self, order: Order) -> Order:
        order.id = self._order_id_counter
        self._order_id_counter += 1

        for item in order.items:
            item.id = self._order_item_id_counter
            self._order_item_id_counter += 1
            item.order_id = order.id

        self._orders[order.id] = order
        return order


    def update(self, order: Order) -> Order:
        if order.id not in self._orders:
            raise ValueError(f'Order {order.id} does not exist')

        self._orders[order.id] = order
        return order


    def list_by_user(self, user_id: int) -> List[Order]:
        return [order for order in self._orders.values() if order.user_id == user_id]

    def list_by_status(self, status: str) -> List[Order]:
        return [order for order in self._orders.values() if order.status == status]

    def list_all(self) -> List[Order]:
        return list(self._orders.values())