from typing import Dict, List


from app.domain.models.review import Review
from app.repositories.interfaces import ReviewData


class ReviewDataRepository(ReviewData):
    def __init__(self):
        self._reviews: Dict[int, Review] = {}
        self._id_counter: int = 1


    def add(self, review: Review) -> Review:
        review._id = self._id_counter
        self._id_counter += 1
        self._reviews[review._id] = review
        return review


    def list_for_dish(self, dish_id: int) -> List[Review]:
        return [review for review in self._reviews.values() if review.dish_id == dish_id]

    def list_for_user(self, user_id: int) -> List[Review]:
        return [review for review in self._reviews.values() if review.user_id == user_id]

