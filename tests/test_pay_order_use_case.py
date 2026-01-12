import pytest
from decimal import Decimal
from domain.order import Order, OrderLine
from domain.value_objects import Money
from application.use_cases import PayOrderUseCase
from infrastructure.repositories import InMemoryOrderRepository, FakePaymentGateway

@pytest.fixture
def repository():
    repo = InMemoryOrderRepository()
    line = OrderLine("prod-1", 2, Money(Decimal("50.0")))
    order = Order("order-1", [line])
    repo.add(order)
    return repo

@pytest.fixture
def payment_gateway():
    return FakePaymentGateway()

def test_successful_payment(repository, payment_gateway):
    use_case = PayOrderUseCase(repository, payment_gateway)
    result = use_case.execute("order-1")
    
    assert result["status"] == "paid"
    assert result["total"] == 100.0

def test_cannot_pay_empty_order():
    repo = InMemoryOrderRepository()
    with pytest.raises(ValueError, match="Заказ не может быть пустым"):
        Order("empty-order", [])
    
def test_cannot_pay_already_paid_order(repository, payment_gateway):
    use_case = PayOrderUseCase(repository, payment_gateway)
    use_case.execute("order-1")
    
    with pytest.raises(ValueError, match="Заказ уже оплачен"):
        use_case.execute("order-1")  

def test_cannot_modify_paid_order(repository, payment_gateway):
    use_case = PayOrderUseCase(repository, payment_gateway)
    use_case.execute("order-1")
    
    order = repository.get_by_id("order-1")
    assert order.is_paid()

def test_total_calculation():
    line1 = OrderLine("p1", 2, Money(Decimal("30.0")))
    line2 = OrderLine("p2", 1, Money(Decimal("40.0")))
    order = Order("test", [line1, line2])
    
    assert order.total == Money(Decimal("100.0"))