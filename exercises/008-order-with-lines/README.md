# `008` Order with Lines

An order has several lines, and each line is a product with its quantity. You need **two** dataclasses, and one of them has a list of the other.

An empty list can't be a default value in a dataclass. If you write `lines: list = []`, Python stops with an error, because all the orders would share **the same list**. It is written like this:

```py
from dataclasses import dataclass, field


@dataclass
class Playlist:
    name: str
    songs: list = field(default_factory=list)
```

`default_factory=list` means "create a new empty list for each playlist".

## 📝 Instructions:

1. Create a dataclass `OrderLine` with `product`, `price` and `quantity`, and a method `subtotal()` that returns the price multiplied by the quantity.

2. Create a dataclass `Order` with `customer` and `lines`, which is an empty list by default.

3. Add two methods to `Order`:
   - `add_line(line)` adds an `OrderLine` to the order.
   - `total()` returns the sum of the subtotals of its lines. Without lines, it's `0`.

## 📎 Example:

```py
order = Order("Ana")
order.add_line(OrderLine("Notebook", 3.5, 2))
order.add_line(OrderLine("Pen", 1.0, 4))
print(order.total())  # 11.0
print(len(order.lines))  # 2
```

## 💡 Hints:

+ The types of the fields are `str`, `float`, `int` and `list`.

+ `total()` doesn't need to know the price: it calls `line.subtotal()` for each line.
