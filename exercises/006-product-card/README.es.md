# `006` Ficha de producto

Muchas clases empiezan igual: un `__init__` que solo copia sus parámetros en atributos. Una **dataclass** escribe esa parte por ti, y también el `__repr__`:

```py
from dataclasses import dataclass


@dataclass
class City:
    name: str
    country: str
    visits: int = 0


print(City("Lima", "Peru"))  # City(name='Lima', country='Peru', visits=0)
```

Cada línea es un **campo**: su nombre, dos puntos y su tipo. `visits` tiene un valor por defecto, así que puedes no darlo. Una dataclass también puede tener métodos, como cualquier otra clase.

## 📝 Instrucciones:

1. Crea una dataclass llamada `Product` con tres campos: `name` (`str`), `price` (`float`) y `quantity` (`int`), que es `0` por defecto.

2. Añade un método `total_value()` que retorne el precio multiplicado por la cantidad.

## 📎 Ejemplo:

```py
lamp = Product("Lamp", 24.5, 2)
print(lamp)  # Product(name='Lamp', price=24.5, quantity=2)
print(lamp.total_value())  # 49.0
print(Product("Mug", 6.0))  # Product(name='Mug', price=6.0, quantity=0)
```

## 💡 Pistas:

+ No escribas `__init__`: lo hace `@dataclass`.

+ En el método sigues necesitando `self`: `self.price`.
