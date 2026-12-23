import importlib.util
import os
import sys
import typing
from dataclasses import fields, is_dataclass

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


@pytest.mark.it("Product should be a dataclass with the fields name, price and quantity")
def test_fields():
    Product = get_class("Product")
    assert is_dataclass(Product), "Write @dataclass on the line above the class"
    names = [field.name for field in fields(Product)]
    assert names == ["name", "price", "quantity"], f"The fields should be name, price and quantity, but they are {names}"


@pytest.mark.it("The fields should have the types str, float and int")
def test_types():
    hints = typing.get_type_hints(get_class("Product"))
    assert hints["name"] is str, "The type of name should be str"
    assert hints["price"] in (float, int | float), "The type of price should be float"
    assert hints["quantity"] is int, "The type of quantity should be int"


@pytest.mark.it("quantity should be 0 by default")
def test_default_quantity():
    product = get_class("Product")("Mug", 6.0)
    assert product.quantity == 0, f"The quantity should be 0, but it is {product.quantity!r}"
    assert repr(product) == "Product(name='Mug', price=6.0, quantity=0)", "@dataclass creates the text. Don't write __repr__"


@pytest.mark.it("total_value() should return the price multiplied by the quantity")
def test_total_value():
    Product = get_class("Product")
    result = Product("Lamp", 24.5, 2).total_value()
    assert result is not None, "total_value() returned None. Did you forget the return statement?"
    assert result == pytest.approx(49), f"It should return 49.0, but it returned {result!r}"
    assert Product("Mug", 6.0).total_value() == 0, "With a quantity of 0, it should return 0"
