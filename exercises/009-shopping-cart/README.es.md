# `009` Carrito de compras

Tu carrito tiene que responder tres preguntas: cuántas unidades hay, cuánto cuesta y si pudo quitar un producto.

Tú decides lo que hay dentro, pero el resto del programa solo usa los métodos.

## 📝 Instrucciones:

1. Crea una dataclass `CartItem` con `name` (`str`), `price` (`float`) y `quantity` (`int`, `1` por defecto), y un método `subtotal()`.

2. Crea una clase `ShoppingCart` con un atributo `items`: un diccionario que empieza vacío. La clave es el nombre del producto y el valor es su `CartItem`.

3. Añade estos métodos a `ShoppingCart`:

| Método | Qué hace |
| ------ | -------- |
| `add_item(name, price, quantity=1)` | añade el producto. Si ya está en el carrito, solo aumenta su cantidad |
| `remove_item(name)` | quita el producto y retorna `True`. Si no está, no cambia nada y retorna `False` |
| `count_units()` | retorna la suma de todas las cantidades |
| `total()` | retorna la suma de todos los subtotales, redondeada a 2 decimales |

## 📎 Ejemplo:

```py
cart = ShoppingCart()
cart.add_item("apple", 0.5, 4)
cart.add_item("bread", 2.25)
cart.add_item("apple", 0.5, 2)

print(cart.items["apple"])  # CartItem(name='apple', price=0.5, quantity=6)
print(cart.count_units())  # 7
print(cart.total())  # 5.25
print(cart.remove_item("bread"))  # True
print(cart.remove_item("cheese"))  # False
```

## 💡 Pistas:

+ `if name in self.items:` te dice si el producto ya está en el carrito.

+ `self.items[name].quantity += quantity` cambia el elemento que ya está.

+ `self.items.pop(name)` elimina una clave del diccionario. Comprueba antes que está.
