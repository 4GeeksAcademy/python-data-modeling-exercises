# `005` Biblioteca

Un objeto puede tener otros objetos dentro. Una biblioteca **tiene** libros, así que su atributo `books` es una lista de objetos `Book`. Esto se llama **composición**.

Cada clase hace su parte: `Book` conoce su título y su autor, y `Library` sabe buscar en sus libros.

## 📝 Instrucciones:

1. La clase `Book` ya está en `app.py`. Crea una clase llamada `Library`, con un atributo `books` que empieza como una lista vacía.

2. `add_book(book)` añade un objeto `Book` a la lista.

3. `count_books()` retorna cuántos libros hay.

4. `find_by_author(author)` retorna una lista con los **títulos** de los libros de ese autor, en el orden en que se añadieron.

## 📎 Ejemplo:

```py
library = Library()
library.add_book(Book("1984", "George Orwell"))
library.add_book(Book("Dune", "Frank Herbert"))
library.add_book(Book("Animal Farm", "George Orwell"))

print(library.count_books())  # 3
print(library.find_by_author("George Orwell"))  # ['1984', 'Animal Farm']
```

## 💡 Pista:

+ Cada elemento de `self.books` es un objeto: `book.author` es su autor y `book.title` es su título.
