import importlib.util
import inspect
import os
import sys
import types
import typing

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


def simplify(hint):
    """Turn equivalent types, such as List[str] and list[str], or Optional[str] and str | None, into the same value."""
    origin, arguments = typing.get_origin(hint), typing.get_args(hint)
    if origin is None:
        return hint
    if origin in (typing.Union, types.UnionType):
        members = {simplify(argument) for argument in arguments}
        return float if members == {int, float} else frozenset(members)
    return origin, tuple(simplify(argument) for argument in arguments)


def check_types(name, parameters, returns):
    function = get_class(name)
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
    if simplify(found) == simplify(expected):
        return
    assert found not in (list, dict), f"{message} is only {found.__name__}. Say also what it has inside, between square brackets"
    shown = found.__name__ if isinstance(found, type) and not typing.get_args(found) else str(found)
    pytest.fail(f"{message} is not correct: it is {shown}. Look at the table of the instructions")


@pytest.mark.it("count_words should have the correct types")
def test_count_words():
    check_types("count_words", [list[str]], dict[str, int])


@pytest.mark.it("total_price should have the correct types")
def test_total_price():
    check_types("total_price", [dict[str, float]], float)


@pytest.mark.it("find_long_word should have the correct types")
def test_find_long_word():
    check_types("find_long_word", [list[str], int], str | None)


@pytest.mark.it("The functions should do the same as before")
def test_same_behavior():
    app = load_app()
    assert app.count_words(["a", "b", "a"]) == {"a": 2, "b": 1}, "Don't change what count_words does"
    assert app.total_price({"a": 1.5, "b": 2.0}) == 3.5, "Don't change what total_price does"
    assert app.find_long_word(["a", "bbb"], 2) == "bbb", "Don't change what find_long_word does"
    assert app.find_long_word(["a"], 2) is None, "Don't change what find_long_word does"
