# `010` Typed Functions

This code works, but you have to read each function to know what to give it. Is `rate` 21 or 0.21? Does `format_name` return a text or print it?

**Type hints** answer part of those questions in the first line of the function:

```py
def repeat(text: str, times: int) -> str:
    return text * times
```

`text` is a text, `times` is a whole number, and the function returns a text. Python doesn't check the types when it runs the program: they help the people who read the code, and the editor, which warns you about mistakes.

## 📝 Instructions:

Add type hints to the parameters and the return value of the four functions. Don't change what they do.

| Function | Receives | Returns |
| -------- | -------- | ------- |
| `add_tax` | a price and a rate, with decimals | a number with decimals |
| `format_name` | two texts | a text |
| `is_adult` | a whole number | `True` or `False` |
| `show_line` | a whole number | nothing, it only prints |

## 💡 Hints:

+ The types you need are `str`, `int`, `float` and `bool`.

+ A function that returns nothing is written with `-> None`.
