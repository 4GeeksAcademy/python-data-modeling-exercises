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


def get_classes():
    app = load_app()
    for name in ("Visit", "Pet", "Owner"):
        assert isinstance(getattr(app, name, None), type), f"Create a class called {name} in app.py"
    return app.Visit, app.Pet, app.Owner


def check_data(thing, expected):
    for name, value in expected.items():
        assert hasattr(thing, name), f"{type(thing).__name__} should have {name}"
        assert getattr(thing, name) == value, f"{name} should be {value!r}, but it is {getattr(thing, name)!r}"


@pytest.mark.it("Visit, Pet and Owner should keep their data")
def test_data():
    Visit, Pet, Owner = get_classes()
    check_data(Visit("2026-05-01", "surgery", 200), {"date": "2026-05-01", "reason": "surgery", "cost": 200})
    check_data(Pet("Rex", "dog"), {"name": "Rex", "species": "dog", "visits": []})
    check_data(Owner("Luis", "555-0102"), {"name": "Luis", "phone": "555-0102", "pets": []})


@pytest.mark.it("add_visit and add_pet should add the object to the list")
def test_relationships():
    Visit, Pet, Owner = get_classes()
    owner, pet, visit = Owner("Luis", "555-0102"), Pet("Rex", "dog"), Visit("2026-05-01", "surgery", 200)
    owner.add_pet(pet)
    pet.add_visit(visit)
    assert len(owner.pets) == 1 and owner.pets[0] is pet, "owner.pets should have the pet you added"
    assert len(pet.visits) == 1 and pet.visits[0] is visit, "pet.visits should have the visit you added"


@pytest.mark.it("total_spent should add up all the visits of all the pets")
def test_total_spent():
    Visit, Pet, Owner = get_classes()
    owner, rex, kiwi = Owner("Luis", "555-0102"), Pet("Rex", "dog"), Pet("Kiwi", "parrot")
    owner.add_pet(rex)
    owner.add_pet(kiwi)
    rex.add_visit(Visit("2026-05-01", "surgery", 200))
    rex.add_visit(Visit("2026-05-09", "checkup", 20.5))
    kiwi.add_visit(Visit("2026-05-10", "checkup", 15))
    assert owner.total_spent() == 235.5, f"200 + 20.5 + 15 is 235.5, but total_spent() returned {owner.total_spent()!r}"


@pytest.mark.it("total_spent should be 0 without pets or without visits")
def test_no_visits():
    _, Pet, Owner = get_classes()
    owner = Owner("Eva", "555-0103")
    assert owner.total_spent() == 0, f"Without pets it should be 0, but it is {owner.total_spent()!r}"
    owner.add_pet(Pet("Nube", "rabbit"))
    assert owner.total_spent() == 0, f"Without visits it should be 0, but it is {owner.total_spent()!r}"


@pytest.mark.it("Each owner and each pet should have their own list")
def test_independent_lists():
    Visit, Pet, Owner = get_classes()
    first, second, rex, kiwi = Owner("Ana", "1"), Owner("Luis", "2"), Pet("Rex", "dog"), Pet("Kiwi", "parrot")
    first.add_pet(rex)
    rex.add_visit(Visit("2026-05-01", "checkup", 20))
    assert second.pets == [] and kiwi.visits == [], "Two objects are sharing the same list"
