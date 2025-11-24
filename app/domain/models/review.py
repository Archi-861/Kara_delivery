from dataclasses import dataclass
from datetime import datetime


@dataclass
class Review:
    id: int
    user_id: int
    dish_id: int
    rating: int
    comment: str
    created_time: datetime

