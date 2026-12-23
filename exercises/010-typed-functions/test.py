import importlib.util
import inspect
import os
import typing

import pytest

APP_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "app.py")


def load_app():
    """Load the student's app.py as a fresh module."""
    spec = importlib.util.spec_from_file_location("student_app", APP_PATH)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def get_function(name):
    function = getattr(load_app(), name, None)
    assert callable(function), f"Define a function called {name} in app.py"
    return function


NAMES = {str: "str", int: "int", float: "float", bool: "bool", type(None): "None"}


def check_types(name, parameters, returns):
    function = get_function(name)
    try:
        hints = typing.get_type_hints(function)
    except NameError as error:
        pytest.fail(f"There is a type that Python doesn't know in {name}: {error}")
    names = list(inspect.signature(function).parameters)
    assert len(names) == len(parameters), f"{name} should have {len(parameters)} parameter(s)"
    for parameter, expected in zip(names, parameters):
        assert parameter in hints, f"The parameter {parameter} of {name} has no type"
        check_type(hints[parameter], expected, f"The type of {parameter} in {name}")
    assert "return" in hints, f"Write the type that {name} returns, with ->"
    check_type(hints["return"], returns, f"The return type of {name}")


def check_type(found, expected, message):
    accepted = [expected]
    if expected is float:
        accepted += [int | float]
    assert found in accepted, f"{message} should be {NAMES[expected]}, but it is {NAMES.get(found, found)}"


@pytest.mark.it("add_tax should have the correct types")
def test_add_tax():
    check_types("add_tax", [float, float], float)


@pytest.mark.it("format_name should have the correct types")
def test_format_name():
    check_types("format_name", [str, str], str)


@pytest.mark.it("is_adult should have the correct types")
def test_is_adult():
    check_types("is_adult", [int], bool)


@pytest.mark.it("show_line should have the correct types")
def test_show_line():
    check_types("show_line", [int], type(None))


@pytest.mark.it("The functions should do the same as before")
def test_same_behavior(capsys):
    app = load_app()
    lines = capsys.readouterr().out.split("\n")[:4]
    assert lines == ["-" * 12, "Torres, Ana", "55.0", "False"], f"The program printed {lines}"
    assert app.add_tax(100, 0.25) == 125 and app.format_name("A", "B") == "B, A" and app.is_adult(18) is True
