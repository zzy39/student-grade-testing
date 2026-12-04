
import pytest

from gradebook.core import Assessment, Gradebook, GradebookError


def test_blank_assessment_name_rejected():
    """A whitespace-only assessment name must be rejected."""
    with pytest.raises(
        GradebookError,
        match="Assessment name cannot be blank",
    ):
        Assessment("   ", 0.5)


def test_blank_student_id_rejected():
    """A whitespace-only student ID must be rejected."""
    book = Gradebook()

    with pytest.raises(
        GradebookError,
        match="Student ID and name are required",
    ):
        book.add_student("   ", "Alice")


def test_blank_rename_name_rejected():
    """Renaming a student to whitespace must be rejected."""
    book = Gradebook()
    book.add_student("S001", "Alice")

    with pytest.raises(
        GradebookError,
        match="Student name cannot be blank",
    ):
        book.rename_student("S001", "   ")

