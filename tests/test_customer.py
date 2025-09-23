import pytest
from customer import Customer
from coffee import Coffee
from order import Order


@pytest.fixture(autouse=True)
def run_around_tests():
    # Reset global lists before and after each test
    Customer.all_customers.clear()
    Coffee.all_coffees.clear()
    Order.all_orders.clear()
    yield
    Customer.all_customers.clear()
    Coffee.all_coffees.clear()
    Order.all_orders.clear()


def test_customer_initialization_valid():
    cust = Customer("Ann")
    assert cust.name == "Ann"
    assert cust in Customer.all_customers


def test_customer_initialization_invalid_name_type():
    with pytest.raises(Exception):
        Customer(123)  # not a string


def test_customer_initialization_invalid_name_length_too_short():
    with pytest.raises(Exception):
        Customer("")  # empty string


def test_customer_initialization_invalid_name_length_too_long():
    with pytest.raises(Exception):
        Customer("ABCDEFGHIJKLMNOP")  # 16 chars, too long


def test_customer_name_can_be_updated():
    cust = Customer("Ann")
    cust.name = "Brian"
    assert cust.name == "Brian"


def test_orders_and_coffees_relationships():
    cust = Customer("Ann")
    latte = Coffee("Latte")
    mocha = Coffee("Mocha")

    o1 = cust.create_order(latte, 5.0)
    o2 = cust.create_order(mocha, 6.0)

    assert o1 in cust.orders()
    assert o2 in cust.orders()
    assert latte in cust.coffees()
    assert mocha in cust.coffees()


def test_create_order_returns_order_instance():
    cust = Customer("Ann")
    latte = Coffee("Latte")
    order = cust.create_order(latte, 5.5)

    assert isinstance(order, Order)
    assert order.customer == cust
    assert order.coffee == latte
    assert order.price == 5.5
