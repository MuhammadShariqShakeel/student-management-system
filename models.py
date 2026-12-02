from dataclasses import dataclass


@dataclass
class Student:
    """Represent a student record."""
    id: int
    name: str
    mark: float

    def to_dict(self) -> dict:
        """Convert the student object into a dictionary."""
        return {
            "id": self.id,
            "name": self.name,
            "mark": self.mark
        }