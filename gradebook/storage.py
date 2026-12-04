import logging
"""Persist gradebooks as JSON; import/export grades as a CSV table."""
import csv
import json
from pathlib import Path
from .core import Gradebook, GradebookError


def save_json(book: Gradebook, filepath):
    data = {
        "assessments": [{"name": a.name, "weight": str(a.weight)} for a in book.assessments.values()],
        "students": [{"id": s.student_id, "name": s.name,
                      "grades": {k: str(v) for k, v in s.grades.items()}}
                     for s in book.students.values()],
    }
    Path(filepath).write_text(json.dumps(data, indent=2), encoding="utf-8")


def load_json(filepath) -> Gradebook:
    data = json.loads(Path(filepath).read_text(encoding="utf-8"))
    if (
        not isinstance(data, dict)
        or not isinstance(data.get("assessments"), list)
        or not isinstance(data.get("students"), list)
    ):
        raise GradebookError("Invalid JSON gradebook structure")

    book = Gradebook()
    for assessment in data["assessments"]:
        book.add_assessment(assessment["name"], assessment["weight"])
    for student in data["students"]:
        book.add_student(student["id"], student["name"])
        for assessment, score in student["grades"].items():
            book.record_grade(student["id"], assessment, score)
    return book


def export_csv(book: Gradebook, filepath):
    assessment_names = list(book.assessments)
    with Path(filepath).open("w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["student_id", "name", *assessment_names])
        for s in book.students.values():
            writer.writerow([s.student_id, s.name, *[str(s.grades.get(a, "")) for a in assessment_names]])


logger = logging.getLogger(__name__)

def import_csv(filepath, assessment_weights: dict) -> Gradebook:
    """CSV header: student_id,name,<assessment names>; weights provided separately."""
    book = Gradebook()
    for name, weight in assessment_weights.items():
        book.add_assessment(name, weight)
    with Path(filepath).open(newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        expected = {"student_id", "name", *assessment_weights}
        if reader.fieldnames is None or set(reader.fieldnames) != expected:
            raise GradebookError("CSV header does not match assessments")
        for line_number, row in enumerate(reader, start=2):
            if None in row or any(
                row.get(field) is None
                for field in ("student_id", "name")
            ):
                logger.warning(
                    "CSV import rejected at line %d: missing required fields",
                    line_number,
                )
                raise GradebookError("Malformed CSV row: missing required fields")

            book.add_student(row["student_id"], row["name"])
            for assessment in assessment_weights:
                if row[assessment] not in (None, ""):
                    book.record_grade(row["student_id"].strip(), assessment, row[assessment])
    return book
