# `005` Library

An object can have other objects inside. A library **has** books, so its attribute `books` is a list of `Book` objects. This is called **composition**.

Each class does its own part: `Book` knows its title and its author, and `Library` knows how to search in its books.

## 📝 Instructions:

1. The class `Book` is already in `app.py`. Create a class called `Library`, with an attribute `books` that starts as an empty list.

2. `add_book(book)` adds a `Book` object to the list.

3. `count_books()` returns how many books there are.

4. `find_by_author(author)` returns a list with the **titles** of the books by that author, in the order in which they were added.

## 📎 Example:

```py
library = Library()
library.add_book(Book("1984", "George Orwell"))
library.add_book(Book("Dune", "Frank Herbert"))
library.add_book(Book("Animal Farm", "George Orwell"))

print(library.count_books())  # 3
print(library.find_by_author("George Orwell"))  # ['1984', 'Animal Farm']
```

## 💡 Hint:

+ Each item of `self.books` is an object: `book.author` is its author and `book.title` is its title.
