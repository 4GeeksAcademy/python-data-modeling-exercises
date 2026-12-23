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


def tank_with(capacity, liters):
    tank = get_class("WaterTank")(capacity)
    tank.fill(liters)
    return tank


@pytest.mark.it("A new tank should have its capacity and a level of 0")
def test_new_tank():
    tank = get_class("WaterTank")(80)
    assert tank.capacity == 80, "Store the capacity in self.capacity"
    assert tank.level == 0, "The level should start at 0"


@pytest.mark.it("fill() should add water")
def test_fill():
    tank = tank_with(100, 20)
    tank.fill(30)
    assert tank.level == 50, f"After filling 20 and 30, the level should be 50, but it is {tank.level}"


@pytest.mark.it("The level should never be greater than the capacity")
def test_fill_too_much():
    tank = tank_with(100, 70)
    tank.fill(50)
    assert tank.level == 100, f"The tank has a capacity of 100, but its level is {tank.level}"
    assert tank.capacity == 100, "The capacity should not change"


@pytest.mark.it("use() should take out water and return the liters")
def test_use():
    tank = tank_with(100, 60)
    result = tank.use(25)
    assert result == 25, f"use(25) should return 25, but it returned {result!r}"
    assert tank.level == 35, f"60 - 25 should leave 35, but the level is {tank.level}"


@pytest.mark.it("use() should take out only what is left when there is not enough water")
def test_use_too_much():
    tank = tank_with(100, 40)
    result = tank.use(90)
    assert result == 40, f"With 40 liters left, use(90) should return 40, but it returned {result!r}"
    assert tank.level == 0, f"The level should be 0, but it is {tank.level}"
    assert tank.use(5) == 0, "With an empty tank, use(5) should return 0"


@pytest.mark.it("Two tanks should be independent")
def test_two_tanks():
    WaterTank = get_class("WaterTank")
    first, second = WaterTank(10), WaterTank(10)
    first.fill(4)
    assert second.level == 0, "Filling one tank should not change the other one"
