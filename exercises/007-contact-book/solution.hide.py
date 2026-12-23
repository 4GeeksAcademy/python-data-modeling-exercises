from dataclasses import dataclass

data = [
    {"name": "Ana", "city": "Madrid", "phone": "555-0101"},
    {"name": "Luis", "city": "Lima"},
    {"name": "Eva", "city": "Madrid", "phone": "555-0103"},
]


@dataclass
class Contact:
    name: str
    city: str
    phone: str = ""


def create_contacts(data):
    return [Contact(item["name"], item["city"], item.get("phone", "")) for item in data]


def names_in_city(contacts, city):
    return [contact.name for contact in contacts if contact.city == city]


contacts = create_contacts(data)
print(names_in_city(contacts, "Madrid"))
