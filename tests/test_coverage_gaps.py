
import pytest

from gradebook.core import Gradebook, GradebookError


def test_duplicate_assessment_name_rejected():
    book = Gradebook()
    book.add_assessment("Exam", 0.6)

    with pytest.raises(GradebookError, match="Duplicate assessment name"):
        book.add_assessment("Exam", 0.4)


def test_invalid_missing_mode_rejected():
    book = Gradebook()
    book.add_student("S001", "Alice")
    book.add_assessment("Exam", 1)

    with pytest.raises(GradebookError, match="missing must be"):
        book.weighted_total("S001", missing="ignore")

