import pytest
from order import Order
from customer import Customer
from coffee import Coffee


@pytest.fixture(autouse=True)
def run_around_tests():
    Order.all_orders.clear()
    Customer.all_customers.clear()
    Coffee.all_coffees.clear()
    yield
    Order.all_orders.clear()
    Customer.all_customers.clear()
    Coffee.all_coffees.clear()


def test_order_initialization_valid():
    cust = Customer("Ann")
    latte = Coffee("Latte")
    order = Order(cust, latte, 5.0)

    assert order.customer == cust
    assert order.coffee == latte
    assert order.price == 5.0
    assert order in Order.all_orders


def test_order_invalid_price_type():
    cust = Customer("Ann")
    latte = Coffee("Latte")
    with pytest.raises(Exception):
        Order(cust, latte, "five")  # not a number


def test_order_invalid_price_too_low():
    cust = Customer("Ann")
    latte = Coffee("Latte")
    with pytest.raises(Exception):
        Order(cust, latte, 0.5)  # below 1.0


def test_order_invalid_price_too_high():
    cust = Customer("Ann")
    latte = Coffee("Latte")
    with pytest.raises(Exception):
        Order(cust, latte, 15.0)  # above 10.0


def test_order_invalid_customer():
    latte = Coffee("Latte")
    with pytest.raises(Exception):
        Order("Ann", latte, 5.0)  # not a Customer instance


def test_order_invalid_coffee():
    cust = Customer("Ann")
    with pytest.raises(Exception):
        Order(cust, "Latte", 5.0)  # not a Coffee instance
