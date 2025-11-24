from dataclasses import dataclass
from datetime import datetime
from typing import List, Optional


STATUS_ACCEPTED = 'accepted'
STATUS_COOKING = 'cooking'
STATUS_DELIVERING = 'delivering'
STATUS_DONE = 'done'
STATUS_CANCELED = 'canceled'

PAYMENT_VARIANT = 'cash_on_delivery'


@dataclass
class OrderItem:
    id: int
    order_id: int
    dish_id: int
    quantity: int
    price: float


@dataclass
class Order:
    id: int
    user_id: int
    created_time: datetime
    delivery_time: datetime
    status: str
    payment_variant: str
    delivery_address: str
    customer_name: str
    customer_phone: str
    items: Optional[List[OrderItem]] = None
