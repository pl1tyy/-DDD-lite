from typing import Dict
from domain.order import Order
from application.use_cases import OrderRepository, PaymentGateway
from domain.value_objects import Money

class InMemoryOrderRepository:
    def __init__(self):
        self._orders: Dict[str, Order] = {}

    def add(self, order: Order):
        self._orders[order.id] = order

    def get_by_id(self, order_id: str) -> Order:
        if order_id not in self._orders:
            raise ValueError(f"Заказ {order_id} не найден")
        return self._orders[order_id]

    def save(self, order: Order) -> None:
        self._orders[order.id] = order


class FakePaymentGateway:
    def charge(self, order_id: str, amount: Money) -> bool:
        return True