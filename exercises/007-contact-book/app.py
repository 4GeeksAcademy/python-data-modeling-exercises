from dataclasses import dataclass

data = [
    {"name": "Ana", "city": "Madrid", "phone": "555-0101"},
    {"name": "Luis", "city": "Lima"},
    {"name": "Eva", "city": "Madrid", "phone": "555-0103"},
]

# Create the dataclass Contact here


def create_contacts(data):
    # Your code here
    return []


def names_in_city(contacts, city):
    return [contact["name"] for contact in contacts if contact["city"] == city]


print(names_in_city(data, "Madrid"))
