def count_words(words: list[str]) -> dict[str, int]:
    counts = {}
    for word in words:
        counts[word] = counts.get(word, 0) + 1
    return counts


def total_price(prices: dict[str, float]) -> float:
    total = 0.0
    for price in prices.values():
        total += price
    return total


def find_long_word(words: list[str], length: int) -> str | None:
    for word in words:
        if len(word) > length:
            return word
    return None


print(count_words(["tea", "milk", "tea"]))
print(total_price({"tea": 2.5, "milk": 1.25}))
print(find_long_word(["tea", "milk"], 3))
print(find_long_word(["tea", "milk"], 10))
