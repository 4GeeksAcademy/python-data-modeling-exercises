# `011` Typed Collections

`list` says that something is a list, but a list of what? You can say it between square brackets:

| Type | Meaning |
| ---- | ------- |
| `list[str]` | a list of texts |
| `dict[str, int]` | a dictionary with texts as keys and whole numbers as values |
| `str \| None` | a text, or `None` when there is nothing to return |

The last one is very useful: it warns the person who calls the function that they may receive `None`, and that they have to check it.

## 📝 Instructions:

Add type hints to the parameters and the return value of the three functions. Don't change what they do.

| Function | Receives | Returns |
| -------- | -------- | ------- |
| `count_words` | a list of texts | a dictionary with each word and how many times it appears |
| `total_price` | a dictionary with product names and prices with decimals | a number with decimals |
| `find_long_word` | a list of texts and a whole number | a text, or `None` if there isn't one |

## 💡 Hint:

+ In the dictionary, the type of the key goes first, and then the type of the value.
