from typing import Protocol
from domain.order import Order
from domain.value_objects import Money

class OrderRepository(Protocol):
    def get_by_id(self, order_id: str) -> Order:
        ...
    
    def save(self, order: Order) -> None:
        ...

class PaymentGateway(Protocol):
    def charge(self, order_id: str, amount: Money) -> bool:
        ...

class PayOrderUseCase:
    def __init__(self, order_repository: OrderRepository, payment_gateway: PaymentGateway):
        self._order_repository = order_repository
        self._payment_gateway = payment_gateway

    def execute(self, order_id: str) -> dict:
        order = self._order_repository.get_by_id(order_id)
        order.pay()
        
        success = self._payment_gateway.charge(order.id, order.total)
        if not success:
            raise RuntimeError("Платёж не прошёл")
        
        self._order_repository.save(order)
        
        return {
            "order_id": order.id,
            "status": order.status.value,
            "total": float(order.total.amount),
            "currency": order.total.currency
        }