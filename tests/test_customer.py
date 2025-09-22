import pytest
from customer import Customer

def test_customer_accepts_valid_name():
    c = Customer("Ann")
    assert c.name == "Ann"

def test_customer_rejects_name_too_long():
    with pytest.raises(Exception):
        Customer("ThisNameIsWayTooLong")

def test_customer_rejects_non_string_name():
    with pytest.raises(Exception):
        Customer(123)

def test_customer_name_can_be_changed():
    c = Customer("Ann")
    c.name = "Jane"
    assert c.name == "Jane"
