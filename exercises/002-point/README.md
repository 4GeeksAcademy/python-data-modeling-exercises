# `002` A Readable Point

If you print an object, Python doesn't know what to show, and you see something like `<__main__.Point object at 0x7f3a...>`. That doesn't help you find a mistake.

`__repr__` is a special method that returns the text for the object. Python calls it when you print the object, and also when the object is inside a list.

```py
class Coin:
    def __init__(self, value):
        self.value = value

    def __repr__(self):
        return f"Coin({self.value})"


print([Coin(1), Coin(2)])  # [Coin(1), Coin(2)]
```

A good text looks like the code you would write to create the object.

## 📝 Instructions:

1. Click **Run** and look at what the program prints.

2. Add a `__repr__` method to the class `Point`. It returns `Point(x, y)`, with the values of that point.

## 📎 Expected result:

```text
Point(1, 2)
[Point(0, 0), Point(-3, 5)]
```

## 💡 Hint:

+ `__repr__` has two underscores on each side. It **returns** the text, it doesn't print it.
