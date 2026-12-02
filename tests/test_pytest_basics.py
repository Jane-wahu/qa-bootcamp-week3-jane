import pytest


# A simple test using assert
def test_addition():
    assert 2 + 3 == 5


# Testing a string
def test_username():
    assert "jane".upper() == "JANE"


# Testing a list
def test_product_list():
    products = ["Hammer", "Pliers", "Drill"]
    assert "Pliers" in products
    assert len(products) == 3


# Parameterized testing
@pytest.mark.parametrize("a, b, expected", [
    (2, 3, 5),
    (5, 5, 10),
    (0, 4, 4)
])
def test_multiple_additions(a, b, expected):
    assert a + b == expected