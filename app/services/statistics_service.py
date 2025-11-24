from datetime import datetime
from typing import Any, Dict


from app.repositories.interfaces import OrderData


class StatisticsService:
    def __init__(self, order_data: OrderData):
        self._order_data = order_data


    def sales_report(self, date_from: datetime, date_to: datetime) -> Dict[str, Any]:
        pass


    def popular_dishes(self, limit: int = 10) -> Any:
        pass