# `012` The Vet Clinic

In a real project nobody tells you which classes to write. Somebody describes a problem, and you decide.

This is what the director of a vet clinic tells you:

> "We keep the **name** and the **phone** of each owner. An owner can bring several pets.
>
> For each pet, I need its **name**, its **species** and all its visits.
>
> For each visit, I write down the **date**, the **reason** and the **cost**.
>
> When an owner calls, they always ask me the same: how much have I spent in total, with all my pets?"

The nouns with their own data are usually classes: **owner**, **pet** and **visit**. The rest of the nouns are their data. "An owner can bring several pets" is a **relationship**: each owner has a list of pets.

## 📝 Instructions:

1. On paper, draw a box for each class with its data, and lines between the boxes that are related.

2. Write the three classes. You can use `@dataclass` or `__init__`.

| Class | Is created with | Methods |
| ----- | --------------- | ------- |
| `Visit` | `date`, `reason`, `cost` | |
| `Pet` | `name`, `species` | `add_visit(visit)` |
| `Owner` | `name`, `phone` | `add_pet(pet)` and `total_spent()` |

3. Each pet keeps its visits in a list called `visits`, which is empty at the beginning. Each owner keeps their pets in a list called `pets`, which is also empty at the beginning.

4. `total_spent()` returns the cost of all the visits of all the pets of the owner.

## 📎 Example:

```py
owner = Owner("Ana", "555-0101")
luna = Pet("Luna", "cat")
owner.add_pet(luna)
luna.add_visit(Visit("2026-03-02", "vaccine", 30))
luna.add_visit(Visit("2026-04-10", "checkup", 25))

print(owner.total_spent())  # 55
```

## 💡 Hints:

+ With `__init__`, create the empty list inside: `self.visits = []`.

+ With `@dataclass`, an empty list is written `visits: list = field(default_factory=list)`, and you import `field` from `dataclasses`. This way, each pet has its own list.

+ For the total you need one loop for the pets and another one for the visits of each pet.
