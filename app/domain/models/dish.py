from dataclasses import dataclass


@dataclass
class Dish:
    id: int
    name: str
    description: str
    price: float
    category_id: int
    is_vegetarian: bool = False
    is_spicy: bool = False
    image_url: str
    is_active: bool = True