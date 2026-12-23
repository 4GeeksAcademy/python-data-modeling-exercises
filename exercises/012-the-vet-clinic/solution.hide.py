from dataclasses import dataclass, field


@dataclass
class Visit:
    date: str
    reason: str
    cost: float


@dataclass
class Pet:
    name: str
    species: str
    visits: list[Visit] = field(default_factory=list)

    def add_visit(self, visit: Visit) -> None:
        self.visits.append(visit)


@dataclass
class Owner:
    name: str
    phone: str
    pets: list[Pet] = field(default_factory=list)

    def add_pet(self, pet: Pet) -> None:
        self.pets.append(pet)

    def total_spent(self) -> float:
        total = 0
        for pet in self.pets:
            for visit in pet.visits:
                total += visit.cost
        return total


owner = Owner("Ana", "555-0101")
luna = Pet("Luna", "cat")
owner.add_pet(luna)
luna.add_visit(Visit("2026-03-02", "vaccine", 30))
luna.add_visit(Visit("2026-04-10", "checkup", 25))
print(owner.total_spent())  # 55
