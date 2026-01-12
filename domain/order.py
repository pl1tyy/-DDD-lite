from enum import Enum
from typing import List
from .value_objects import Money
from decimal import Decimal

class OrderStatus(Enum):
    CREATED = "created"
    PAID = "paid"

class OrderLine:
    def __init__(self, product_id: str, quantity: int, price: Money):
        if quantity <= 0:
            raise ValueError("Количество должно быть положительным")
        self.product_id = product_id
        self.quantity = quantity
        self.price = price

    def total(self) -> Money:
        return Money(self.price.amount * self.quantity, self.price.currency)

class Order:
    def __init__(self, order_id: str, lines: List[OrderLine]):
        if not lines:
            raise ValueError("Заказ не может быть пустым")
        self._id = order_id
        self._lines = lines
        self._status = OrderStatus.CREATED
        self._total = self._calculate_total()

    def _calculate_total(self) -> Money:
        total = Money(Decimal("0"), self._lines[0].price.currency)
        for line in self._lines:
            total = total + line.total()
        return total

    @property
    def id(self) -> str:
        return self._id

    @property
    def lines(self) -> List[OrderLine]:
        return self._lines[:]

    @property
    def status(self) -> OrderStatus:
        return self._status

    @property
    def total(self) -> Money:
        return self._total

    def pay(self):
        if self._status == OrderStatus.PAID:
            raise ValueError("Заказ уже оплачен")
        if not self._lines:
            raise ValueError("Нельзя оплатить пустой заказ")
        self._status = OrderStatus.PAID

    def is_paid(self) -> bool:
        return self._status == OrderStatus.PAID