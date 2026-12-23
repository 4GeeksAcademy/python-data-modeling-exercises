import importlib.util
import os
import sys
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


@pytest.mark.it("OrderLine and Order should be dataclasses with the expected fields")
def test_fields():
    for name, expected in [("OrderLine", ["product", "price", "quantity"]), ("Order", ["customer", "lines"])]:
        student_class = get_class(name)
        assert is_dataclass(student_class), f"Write @dataclass on the line above {name}"
        names = [field.name for field in fields(student_class)]
        assert names == expected, f"The fields of {name} should be {expected}, but they are {names}"


@pytest.mark.it("subtotal() should return the price multiplied by the quantity")
def test_subtotal():
    result = get_class("OrderLine")("Notebook", 3.5, 2).subtotal()
    assert result == pytest.approx(7), f"It should return 7.0, but it returned {result!r}"


@pytest.mark.it("add_line() should store the lines, and total() should add their subtotals")
def test_total():
    OrderLine, order = get_class("OrderLine"), get_class("Order")("Ana")
    order.add_line(OrderLine("Notebook", 3.5, 2))
    order.add_line(OrderLine("Pen", 1.0, 4))
    assert len(order.lines) == 2, f"After adding 2 lines, there are {len(order.lines)}"
    result = order.total()
    assert result == pytest.approx(11), f"The total should be 11.0, but it is {result!r}"


@pytest.mark.it("An order without lines should have a total of 0")
def test_empty_order():
    order = get_class("Order")("Ana")
    assert order.lines == [], "lines should be an empty list by default"
    assert order.total() == 0, f"The total should be 0, but it is {order.total()!r}"


@pytest.mark.it("Two orders should not share their lines")
def test_two_orders():
    Order, OrderLine = get_class("Order"), get_class("OrderLine")
    first, second = Order("Ana"), Order("Luis")
    first.add_line(OrderLine("Pen", 1.0, 1))
    assert second.lines == [], "Use field(default_factory=list), so each order has its own list"
