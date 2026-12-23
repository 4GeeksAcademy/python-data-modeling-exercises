# `007` Contact Book

This program keeps each contact in a dictionary. It works, but it has a problem: if you write `contact["phnoe"]` by mistake, or a contact has no phone, you don't find out until the program stops with an error.

A **dataclass** says from the beginning which data a contact has and the type of each one.

## 📝 Instructions:

1. Click **Run** and look at the result. It must be the same when you finish.

2. Create a dataclass called `Contact` with three fields: `name`, `city` and `phone`. They are texts, and `phone` is `""` by default.

3. Complete `create_contacts(data)`: it receives the list of dictionaries and returns a list of `Contact` objects.

4. Change `names_in_city(contacts, city)` so it works with objects. In an object you write `contact.city`, not `contact["city"]`.

5. At the end of the program, pass the objects to `names_in_city`, instead of the dictionaries.

## 📎 Example:

```py
contacts = create_contacts([{"name": "Eva", "city": "Quito"}])
print(contacts[0])  # Contact(name='Eva', city='Quito', phone='')
```

## 💡 Hints:

+ Write `@dataclass` on the line above `class Contact:`.

+ In a dataclass, the fields with a default value go last.

+ `item.get("phone", "")` gives you `""` when a dictionary has no phone.
