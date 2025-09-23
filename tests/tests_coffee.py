import pytest
from coffee import Coffee
from customer import Customer
from order import Order


@pytest.fixture(autouse=True)
def run_around_tests():
    # Clear all class-level lists before each test to avoid pollution
    Coffee.all_coffees.clear()
    Customer.all_customers.clear()
    Order.all_orders.clear()
    yield
    Coffee.all_coffees.clear()
    Customer.all_customers.clear()
    Order.all_orders.clear()


def test_coffee_initialization_valid():
    c = Coffee("Latte")
    assert c.name == "Latte"
    assert c in Coffee.all_coffees


def test_coffee_initialization_invalid_name_type():
    with pytest.raises(Exception):
        Coffee(123)  # not a string


def test_coffee_initialization_invalid_name_length():
    with pytest.raises(Exception):
        Coffee("A")  # too short


def test_coffee_name_is_immutable():
    c = Coffee("Mocha")
    with pytest.raises(Exception):
        c.name = "Cappuccino"  # should not allow change


def test_orders_and_customers_relationships():
    cust1 = Customer("Ann")
    cust2 = Customer("Brian")
    latte = Coffee("Latte")

    o1 = cust1.create_order(latte) == cust1
