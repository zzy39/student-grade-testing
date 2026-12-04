"""Core gradebook domain logic. Scores and weights use Decimal to avoid float surprises."""
from dataclasses import dataclass, field
from decimal import Decimal, InvalidOperation
from typing import Dict


class GradebookError(ValueError):
    """Invalid gradebook operation or input."""


def decimal_number(value, label: str) -> Decimal:
    if isinstance(value, bool):
        raise GradebookError(f"{label} must be numeric")
    try:
        number = Decimal(str(value))
    except (InvalidOperation, ValueError):
        raise GradebookError(f"{label} must be numeric") from None
    if not number.is_finite():
        raise GradebookError(f"{label} must be finite")
    return number


@dataclass(frozen=True)
class Assessment:
    name: str
    weight: Decimal  # 0 < weight <= 1

    def __post_init__(self):
        if not self.name.strip():
            raise GradebookError("Assessment name cannot be blank")
        weight = decimal_number(self.weight, "weight")
        if not Decimal("0") < weight <= Decimal("1"):
            raise GradebookError("weight must be in (0, 1]")
        object.__setattr__(self, "weight", weight)


@dataclass
class Student:
    student_id: str
    name: str
    grades: Dict[str, Decimal] = field(default_factory=dict)

    def __post_init__(self):
        if not isinstance(self.student_id, str) or not isinstance(self.name, str):
            raise GradebookError("Student ID and name must be strings")

        self.student_id = self.student_id.strip()
        self.name = self.name.strip()

        if not self.student_id or not self.name:
            raise GradebookError("Student ID and name are required")


class Gradebook:
    """Manage students, assessment weights, and scores out of 100."""

    def __init__(self):
        self.students: Dict[str, Student] = {}
        self.assessments: Dict[str, Assessment] = {}

    def add_student(self, student_id: str, name: str) -> None:
        student = Student(student_id, name)
        if student.student_id in self.students:
            raise GradebookError("Duplicate student ID")
        self.students[student.student_id] = student

    def rename_student(self, student_id: str, name: str) -> None:
        student = self._student(student_id)
        if not isinstance(name, str):
            raise GradebookError("Student name must be a string")
        if not name.strip():
            raise GradebookError("Student name cannot be blank")
        student.name = name.strip()

    def remove_student(self, student_id: str) -> None:
        self._student(student_id)
        del self.students[student_id]

    def add_assessment(self, name: str, weight) -> None:
        if not isinstance(name, str):
            raise GradebookError("Assessment name must be a string")
        assessment = Assessment(name.strip(), weight)
        if assessment.name in self.assessments:
            raise GradebookError("Duplicate assessment name")
        if sum((a.weight for a in self.assessments.values()), Decimal("0")) + assessment.weight > 1:
            raise GradebookError("Total assessment weight must not exceed 1")
        self.assessments[assessment.name] = assessment

    def record_grade(self, student_id: str, assessment_name: str, score) -> None:
        student = self._student(student_id)
        if assessment_name not in self.assessments:
            raise GradebookError("Unknown assessment")
        score = decimal_number(score, "score")
        if not Decimal("0") <= score <= Decimal("100"):
            raise GradebookError("score must be between 0 and 100")
        student.grades[assessment_name] = score

    def delete_grade(self, student_id: str, assessment_name: str) -> None:
        student = self._student(student_id)
        if assessment_name not in student.grades:
            raise GradebookError("Grade not found")
        del student.grades[assessment_name]

    def weighted_total(self, student_id: str, missing: str = "zero") -> Decimal:
        """Weighted grade out of 100. missing='zero' treats gaps as zero;
        missing='error' rejects gaps. All weights must sum to 1.
        """
        student = self._student(student_id)
        if sum((a.weight for a in self.assessments.values()), Decimal("0")) != 1:
            raise GradebookError("Assessment weights must sum to 1")
        if missing not in ("zero", "error"):
            raise GradebookError("missing must be 'zero' or 'error'")
        if missing == "error" and any(a not in student.grades for a in self.assessments):
            raise GradebookError("Student has missing grades")
        return sum((student.grades.get(name, Decimal("0")) * a.weight
                    for name, a in self.assessments.items()), Decimal("0"))

    def letter_grade(self, student_id: str, missing: str = "zero") -> str:
        """DEMO scale, not the University of Edinburgh marking scheme."""
        score = self.weighted_total(student_id, missing)
        if score >= 70:
            return "A"
        if score >= 60:
            return "B"
        if score >= 50:
            return "C"
        if score >= 40:
            return "D"
        return "F"

    def class_average(self, missing: str = "zero") -> Decimal:
        if not self.students:
            raise GradebookError("Cannot average an empty class")
        return sum((self.weighted_total(k, missing) for k in self.students), Decimal("0")) / len(self.students)

    def _student(self, student_id: str) -> Student:
        if student_id not in self.students:
            raise GradebookError("Unknown student ID")
        return self.students[student_id]
