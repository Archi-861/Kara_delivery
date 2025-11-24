from typing import List


from app.domain.models.review import Review
from app.repositories.interfaces import OrderData, ReviewData


class ReviewService:
    def __init__(self, review_data: ReviewData, order_data: OrderData):
        self._review_data = review_data
        self._order_data = order_data


    def add_review(self, review: Review) -> Review:
        pass


    def list_reviews_for_dish(self, dish_id: int) -> List[Review]:
        pass
