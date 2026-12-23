import importlib.util
import os
import sys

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


@pytest.mark.it("Point should still store x and y")
def test_attributes():
    point = get_class("Point")(3, 4)
    assert (point.x, point.y) == (3, 4), "Keep self.x and self.y in __init__"


@pytest.mark.it("repr(Point(1, 2)) should be 'Point(1, 2)'")
def test_repr():
    Point = get_class("Point")
    for x, y in [(1, 2), (-3, 5), (0, 0)]:
        result = repr(Point(x, y))
        assert result == f"Point({x}, {y})", f"Expected 'Point({x}, {y})', but it is {result!r}"


@pytest.mark.it("The text should use the values the point has now")
def test_repr_after_change():
    point = get_class("Point")(1, 2)
    point.x = 9
    assert repr(point) == "Point(9, 2)", f"After point.x = 9, expected 'Point(9, 2)', but it is {repr(point)!r}"
