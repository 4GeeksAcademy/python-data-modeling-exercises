import importlib.util
import os
import sys
from dataclasses import is_dataclass

import pytest

APP_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "app.py")


def load_app():
    """Load the student's app.py as a fresh module."""
    spec = importlib.util.spec_from_file_location("student_app", APP_PATH)
    module = importlib.util.module_from_spec(spec)
    sys.modules["student_app"] = module
    spec.loader.exec_module(module)
    return module


def get_class(name):
    student_class = getattr(load_app(), name, None)
    assert callable(student_class), f"Create {name} in app.py"
    return student_class


def filled_cart():
    cart = get_class("ShoppingCart")()
    cart.add_item("apple", 0.5, 4)
    cart.add_item("bread", 2.25)
    cart.add_item("apple", 0.5, 2)
    return cart


@pytest.mark.it("CartItem should be a dataclass with a quantity of 1 by default and a subtotal() method")
def test_cart_item():
    CartItem = get_class("CartItem")
    assert is_dataclass(CartItem), "Write @dataclass on the line above CartItem"
    assert CartItem("milk", 1.5).quantity == 1, "quantity should be 1 by default"
    assert CartItem("milk", 1.5, 3).subtotal() == pytest.approx(4.5), "subtotal() should return the price multiplied by the quantity"


@pytest.mark.it("add_item() should add new products and increase the quantity of the ones in the cart")
def test_add_item():
    cart = filled_cart()
    assert list(cart.items) == ["apple", "bread"], f"The keys of items should be 'apple' and 'bread', but they are {list(cart.items)}"
    assert type(cart.items["apple"]).__name__ == "CartItem", "The values of items should be CartItem objects"
    assert cart.items["apple"].quantity == 6, f"4 apples and 2 more are 6, but the cart has {cart.items['apple'].quantity}"
    assert cart.items["bread"].quantity == 1, "Without a quantity, it should add 1"


@pytest.mark.it("count_units() should return the sum of the quantities")
def test_count_units():
    assert filled_cart().count_units() == 7, "6 apples and 1 bread are 7 units"
    assert get_class("ShoppingCart")().count_units() == 0, "An empty cart should have 0 units"


@pytest.mark.it("total() should return the sum of the subtotals rounded to 2 decimals")
def test_total():
    assert filled_cart().total() == 5.25, f"The total should be 5.25, but it is {filled_cart().total()!r}"
    cart = get_class("ShoppingCart")()
    assert cart.total() == 0, "An empty cart should cost 0"
    cart.add_item("candy", 0.1, 3)
    assert cart.total() == 0.3, f"3 candies at 0.1 should cost 0.3, but the total is {cart.total()!r}. Round it to 2 decimals"


@pytest.mark.it("remove_item() should remove the product and return True")
def test_remove_item():
    cart = filled_cart()
    assert cart.remove_item("apple") is True, "It should return True when it removes the product"
    assert list(cart.items) == ["bread"], "The product should not be in the cart anymore"


@pytest.mark.it("remove_item() should change nothing and return False when the product is not in the cart")
def test_remove_missing_item():
    cart = filled_cart()
    try:
        result = cart.remove_item("cheese")
    except KeyError:
        pytest.fail("remove_item stops with an error when the product isn't there. Check it first")
    assert result is False, f"It should return False, but it returned {result!r}"
    assert cart.count_units() == 7, "The cart should not change"


@pytest.mark.it("Two carts should not share their products")
def test_two_carts():
    filled_cart()
    assert get_class("ShoppingCart")().items == {}, "Create the dictionary inside __init__, with self.items = {}"
