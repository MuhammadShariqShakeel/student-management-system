
def calculate_grade(mark: float) -> str:
    """Calculate a student's grade based on their mark."""
    if (
        not isinstance(mark, (int, float))
        or isinstance(mark, bool)
        or not 0 <= mark <= 100
    ):
        raise ValueError("Mark must be between 0 and 100")

    if mark >= 80:
        return "B"
    elif mark >= 70:
        return "B"
    elif mark >= 60:
        return "C"
    elif mark >= 50:
        return "D"
    else:
        return "F"
