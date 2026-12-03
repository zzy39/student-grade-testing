import pytest

from gradebook.core import Gradebook, GradebookError


def test_rename_student_rejects_nonstring_name():
    book = Gradebook()
    book.add_student("S001", "Alice")

    with pytest.raises(GradebookError):
        book.rename_student("S001", None)
