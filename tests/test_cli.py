
import sys

import pytest

from gradebook import cli


def test_cli_valid_csv(monkeypatch, capsys, tmp_path):
    """Test that a valid CSV can be processed and exported."""

    input_file = tmp_path / "students.csv"
    output_file = tmp_path / "results.csv"

    input_file.write_text(
        "student_id,name,Exam,Coursework\n"
        "S001,Alice,80,90\n"
        "S002,Bob,70,80\n",
        encoding="utf-8",
    )

    monkeypatch.setattr(
        sys,
        "argv",
        [
            "gradebook",
            str(input_file),
            "--out",
            str(output_file),
        ],
    )

    cli.main()

    output = capsys.readouterr().out

    assert "Alice" in output
    assert "Bob" in output
    assert "Class average:" in output
    assert "Exported:" in output
    assert output_file.exists()


def test_cli_missing_csv(monkeypatch, capsys, tmp_path):
    """Test that a missing input file produces an error."""

    missing_file = tmp_path / "missing.csv"

    monkeypatch.setattr(
        sys,
        "argv",
        ["gradebook", str(missing_file)],
    )

    with pytest.raises(SystemExit) as exc:
        cli.main()

    assert exc.value.code == 1
    assert "Error:" in capsys.readouterr().err

