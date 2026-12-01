import pytest
from decimal import Decimal
from gradebook import Gradebook, GradebookError


@pytest.fixture
def book():
    b = Gradebook()
    b.add_assessment("Exam", "0.6")
    b.add_assessment("Coursework", "0.4")
    b.add_student("s01", "Alex")
    return b


def test_weighted_total(book):
    book.record_grade("s01", "Exam", 80)
    book.record_grade("s01", "Coursework", 90)
    assert book.weighted_total("s01") == Decimal("84.0")


@pytest.mark.parametrize("score", [-1, 101, "NaN", "abc", True])
def test_invalid_scores_rejected(book, score):
    with pytest.raises(GradebookError):
        book.record_grade("s01", "Exam", score)


def test_missing_grades_modes(book):
    book.record_grade("s01", "Exam", 70)
    assert book.weighted_total("s01", "zero") == Decimal("42.0")
    with pytest.raises(GradebookError):
        book.weighted_total("s01", "error")


def test_duplicate_student_id(book):
    with pytest.raises(GradebookError):
        book.add_student("s01", "Someone else")


def test_weights_cannot_exceed_one(book):
    with pytest.raises(GradebookError):
        book.add_assessment("Bonus", "0.1")


def test_no_students_average_raises():
    book = Gradebook()
    book.add_assessment("Exam", 1)
    with pytest.raises(GradebookError):
        book.class_average()
