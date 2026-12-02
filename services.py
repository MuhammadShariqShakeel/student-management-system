
from models import Student
from constants import (
    MIN_MARK,
    MAX_MARK,
    STUDENT_NOT_FOUND,
    INVALID_MARK,
    MISSING_FIELDS
)


class StudentService:
    """Provides business operations for student records."""

    def __init__(self):
        """Initialize student storage and ID counter."""
        self.students = []
        self.next_id = 1

    def validate_student(self, name: str, mark: float) -> None:
        """Validate student name and mark."""
        if not isinstance(name, str) or not name.strip():
            raise ValueError(MISSING_FIELDS)

        if (
            not isinstance(mark, (int, float))
            or isinstance(mark, bool)
            or not MIN_MARK <= mark <= MAX_MARK
        ):
            raise ValueError(INVALID_MARK)

    def get_all_students(self) -> list:
        """Return all student records as dictionaries."""
        return [student.to_dict() for student in self.students]

    def add_student(self, name: str, mark: float) -> dict:
        """Validate and add a new student."""
        self.validate_student(name, mark)

        student = Student(self.next_id, name.strip(), mark)
        self.students.append(student)
        self.next_id += 1

        return student.to_dict()

    def update_student(self, student_id: int, name: str, mark: float) -> dict:
        """Update an existing student's information."""
        self.validate_student(name, mark)

        for student in self.students:
            if student.id == student_id:
                student.name = name.strip()
                student.mark = mark
                return student.to_dict()

        raise LookupError(STUDENT_NOT_FOUND)

    def delete_student(self, student_id: int) -> None:
        """Delete a student using their unique ID."""
        for student in self.students:
            if student.id == student_id:
                self.students.remove(student)
                return

        raise LookupError(STUDENT_NOT_FOUND)
