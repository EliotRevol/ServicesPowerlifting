from dataclasses import dataclass

@dataclass
class Athlete:
    id: int | None
    name : str
    weight: int
    experience: int
    sex: str
    club: str
    age: int

    def __post_init__(self):
        if self.weight <= 0:
            raise ValueError("Weight must be positive")
        if not (12 <= self.age <= 90):
            raise ValueError("Age must be between 12 and 90")
        if self.sex not in {"M", "F"}:
            raise ValueError("Sex must be 'M' or 'F'")
        if self.experience < 0:
            raise ValueError("Experience cannot be negative")
