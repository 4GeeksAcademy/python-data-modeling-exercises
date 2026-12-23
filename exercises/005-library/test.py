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


def new_library():
    get_class("Library")
    app = load_app()
    library = app.Library()
    for title, author in [("1984", "George Orwell"), ("Dune", "Frank Herbert"), ("Animal Farm", "George Orwell")]:
        library.add_book(app.Book(title, author))
    return app, library


@pytest.mark.it("A new library should have an empty list of books")
def test_empty_library():
    library = get_class("Library")()
    assert library.books == [], "Create self.books = [] in __init__"
    assert library.count_books() == 0, "count_books() should return 0 when there are no books"


@pytest.mark.it("add_book() should store the Book objects")
def test_add_book():
    app, library = new_library()
    assert len(library.books) == 3, f"After adding 3 books, there are {len(library.books)}"
    assert all(isinstance(book, app.Book) for book in library.books), "books should have Book objects, not texts"


@pytest.mark.it("count_books() should return the number of books")
def test_count_books():
    _, library = new_library()
    assert library.count_books() == 3, f"count_books() should return 3, but it returned {library.count_books()!r}"


@pytest.mark.it("find_by_author() should return the titles of that author")
def test_find_by_author():
    _, library = new_library()
    result = library.find_by_author("George Orwell")
    assert result == ["1984", "Animal Farm"], f"Expected ['1984', 'Animal Farm'], but it returned {result!r}"
    assert library.find_by_author("Nobody") == [], "It should return an empty list if there are no books by that author"


@pytest.mark.it("Two libraries should not share their books")
def test_two_libraries():
    Library = get_class("Library")
    first, second = Library(), Library()
    first.add_book("any book")
    assert second.books == [], "Create the list inside __init__, with self.books = []"
