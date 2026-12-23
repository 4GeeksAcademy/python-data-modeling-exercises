import dataclasses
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


def get_function(name):
    function = getattr(load_app(), name, None)
    assert callable(function), f"Define a function called {name} in app.py"
    return function


DATA = [{"name": "Tom", "city": "Quito", "phone": "555-0200"}, {"name": "Sara", "city": "Lima"}]


def get_class():
    contact_class = getattr(load_app(), "Contact", None)
    assert isinstance(contact_class, type), "Create a class called Contact in app.py"
    assert dataclasses.is_dataclass(contact_class), "Write @dataclass on the line above class Contact"
    return contact_class


@pytest.mark.it("Contact should be a dataclass with the fields name, city and phone, all of type str")
def test_fields():
    fields = {field.name: field.type for field in dataclasses.fields(get_class())}
    assert list(fields) == ["name", "city", "phone"], f"The fields should be name, city and phone, but they are {list(fields)}"
    for name, kind in fields.items():
        assert kind in (str, "str"), f"The type of {name} should be str"


@pytest.mark.it("The phone should be '' by default")
def test_default_phone():
    contact_class = get_class()
    try:
        contact = contact_class("Sara", "Lima")
    except TypeError:
        pytest.fail("Contact('Sara', 'Lima') should work without a phone")
    assert contact.phone == "", f"The phone should be '', but it is {contact.phone!r}"


@pytest.mark.it("create_contacts should turn each dictionary into a Contact")
def test_create_contacts():
    app = load_app()
    assert hasattr(app, "Contact"), "Create a class called Contact in app.py"
    contacts = app.create_contacts(DATA)
    assert len(contacts) == 2, f"There should be 2 contacts, but there are {len(contacts)}"
    assert all(isinstance(contact, app.Contact) for contact in contacts), "create_contacts should return Contact objects"
    values = [(contact.name, contact.city, contact.phone) for contact in contacts]
    assert values == [("Tom", "Quito", "555-0200"), ("Sara", "Lima", "")], f"The contacts have {values}"


@pytest.mark.it("names_in_city should work with Contact objects")
def test_names_in_city():
    app = load_app()
    assert hasattr(app, "Contact"), "Create a class called Contact in app.py"
    contacts = [app.Contact("Tom", "Quito", ""), app.Contact("Sara", "Lima", ""), app.Contact("Leo", "Quito", "")]
    try:
        result = [app.names_in_city(contacts, city) for city in ("Quito", "Paris")]
    except TypeError as error:
        pytest.fail(f"names_in_city still uses the contacts as dictionaries: {error}")
    assert result == [["Tom", "Leo"], []], f"Expected ['Tom', 'Leo'] and [], but it returned {result}"


@pytest.mark.it("The program should print ['Ana', 'Eva']")
def test_output(capsys):
    load_app()
    lines = [line.strip() for line in capsys.readouterr().out.splitlines() if line.strip()]
    assert lines[-1:] == ["['Ana', 'Eva']"], f"The last line should be ['Ana', 'Eva'], but the program printed {lines}"
