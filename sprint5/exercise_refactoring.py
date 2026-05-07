from dataclasses import dataclass
from typing import List

@dataclass(frozen=True)
class Person:
    name: str
    age: int
    preferred_operating_systems: List[str]  # Changed from str to List[str]

@dataclass(frozen=True)
class Laptop:
    id: int
    manufacturer: str
    model: str
    screen_size_in_inches: float
    operating_system: str

def find_possible_laptops(laptops: List[Laptop], person: Person) -> List[Laptop]:
    return [l for l in laptops if l.operating_system in person.preferred_operating_systems]

people = [
    Person(name="Imran", age=22, preferred_operating_systems=["Ubuntu", "Arch Linux"]),
    Person(name="Eliza", age=34, preferred_operating_systems=["Arch Linux"]),
]

laptops = [
    Laptop(1, "Dell", "XPS", 13, "Arch Linux"),
    Laptop(2, "Dell", "XPS", 15, "Ubuntu"),
    Laptop(3, "Dell", "XPS", 15, "Ubuntu"),
    Laptop(4, "Apple", "macBook", 13, "macOS"),
]

for person in people:
    print(f"Possible laptops for {person.name}: {find_possible_laptops(laptops, person)}")