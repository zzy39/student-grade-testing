
import pytest

from gradebook.core import Gradebook, GradebookError


@pytest.mark.parametrize("invalid_name", [None, 123, True])
def test_invalid_assessment_name_type(invalid_name):
    """Assessment names must be strings."""
    book = Gradebook()

    with pytest.raises(GradebookError):
        book.add_assessment(invalid_name, 0.5)

