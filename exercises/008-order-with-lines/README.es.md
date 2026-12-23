# `008` Pedido con líneas

Un pedido tiene varias líneas, y cada línea es un producto con su cantidad. Necesitas **dos** dataclasses, y una de ellas tiene una lista de la otra.

Una lista vacía no puede ser un valor por defecto en una dataclass. Si escribes `lines: list = []`, Python se detiene con un error, porque todos los pedidos compartirían **la misma lista**. Se escribe así:

```py
from dataclasses import dataclass, field


@dataclass
class Playlist:
    name: str
    songs: list = field(default_factory=list)
```

`default_factory=list` significa "crea una lista vacía nueva para cada playlist".

## 📝 Instrucciones:

1. Crea una dataclass `OrderLine` con `product`, `price` y `quantity`, y un método `subtotal()` que retorne el precio multiplicado por la cantidad.

2. Crea una dataclass `Order` con `customer` y `lines`, que es una lista vacía por defecto.

3. Añade dos métodos a `Order`:
   - `add_line(line)` añade una `OrderLine` al pedido.
   - `total()` retorna la suma de los subtotales de sus líneas. Sin líneas, es `0`.

## 📎 Ejemplo:

```py
order = Order("Ana")
order.add_line(OrderLine("Notebook", 3.5, 2))
order.add_line(OrderLine("Pen", 1.0, 4))
print(order.total())  # 11.0
print(len(order.lines))  # 2
```

## 💡 Pistas:

+ Los tipos de los campos son `str`, `float`, `int` y `list`.

+ `total()` no necesita conocer el precio: llama a `line.subtotal()` por cada línea.
