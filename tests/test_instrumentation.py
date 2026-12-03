import logging

import pytest

from gradebook.core import GradebookError
from gradebook.storage import import_csv


def test_missing_csv_fields_produce_warning(tmp_path, caplog):
    """Missing required CSV fields should generate a warning."""

    csv_file = tmp_path / "invalid.csv"
    csv_file.write_text(
        "student_id,name,Exam\n"
        "S001\n",
        encoding="utf-8",
    )

    with caplog.at_level(logging.WARNING):
        with pytest.raises(GradebookError):
            import_csv(csv_file, {"Exam": 1})

    assert "CSV import rejected at line 2" in caplog.text
    assert "missing required fields" in caplog.text


def test_warning_does_not_expose_student_information(tmp_path, caplog):
    """Warnings should not expose student IDs, names or scores."""

    csv_file = tmp_path / "invalid.csv"
    csv_file.write_text(
        "student_id,name,Exam\n"
        "S001,Alice,80,unexpected\n",
        encoding="utf-8",
    )

    with caplog.at_level(logging.WARNING):
        with pytest.raises(GradebookError):
            import_csv(csv_file, {"Exam": 1})

    assert "CSV import rejected at line 2" in caplog.text
    assert "S001" not in caplog.text
    assert "Alice" not in caplog.text
    assert "80" not in caplog.text
