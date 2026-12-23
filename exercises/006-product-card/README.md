# `006` Product Card

Many classes start in the same way: an `__init__` that only copies its parameters into attributes. A **dataclass** writes that part for you, and the `__repr__` too:

```py
from dataclasses import dataclass


@dataclass
class City:
    name: str
    country: str
    visits: int = 0


print(City("Lima", "Peru"))  # City(name='Lima', country='Peru', visits=0)
```

Each line is a **field**: its name, a colon and its type. `visits` has a default value, so you can leave it out. A dataclass can also have methods, as any other class.

## 📝 Instructions:

1. Create a dataclass called `Product` with three fields: `name` (`str`), `price` (`float`) and `quantity` (`int`), which is `0` by default.

2. Add a method `total_value()` that returns the price multiplied by the quantity.

## 📎 Example:

```py
lamp = Product("Lamp", 24.5, 2)
print(lamp)  # Product(name='Lamp', price=24.5, quantity=2)
print(lamp.total_value())  # 49.0
print(Product("Mug", 6.0))  # Product(name='Mug', price=6.0, quantity=0)
```

## 💡 Hints:

+ Don't write `__init__`: `@dataclass` does it.

+ In the method you still need `self`: `self.price`.
