import sys
from dataclasses import dataclass
from enum import Enum
from typing import List

class OperatingSystem(Enum):
    MACOS = "macOS"
    ARCH = "Arch Linux"
    UBUNTU = "Ubuntu"

@dataclass(frozen=True)
class Laptop:
    id: int
    operating_system: OperatingSystem

laptops: List[Laptop] = [
    Laptop(1, OperatingSystem.ARCH),
    Laptop(2, OperatingSystem.UBUNTU),
    Laptop(3, OperatingSystem.UBUNTU),
    Laptop(4, OperatingSystem.MACOS),
]

name = input("Name: ")
age_str = input("Age: ")
os_str = input("Preferred OS (macOS/Arch Linux/Ubuntu): ")

try:
    age = int(age_str)
except ValueError:
    print("Invalid age", file=sys.stderr)
    sys.exit(1)

try:
    preferred_os = OperatingSystem(os_str)
except ValueError:
    print(f"Invalid OS: {os_str}", file=sys.stderr)
    sys.exit(1)

matching = [l for l in laptops if l.operating_system == preferred_os]
print(f"{len(matching)} laptop(s) available with {preferred_os.value}")

# Suggest better option if another OS has more laptops
from collections import Counter
counts = Counter(l.operating_system for l in laptops)
best_os, best_count = counts.most_common(1)[0]
if best_os != preferred_os and best_count > len(matching):
    print(f"Tip: {best_os.value} has {best_count} laptops — better availability!")