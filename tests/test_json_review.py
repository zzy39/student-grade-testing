
import json

import pytest

from gradebook.core import GradebookError
from gradebook.storage import load_json


def test_json_missing_students_field(tmp_path):
    """Missing students field should raise a domain error."""
    path = tmp_path / "invalid.json"

    path.write_text(
        json.dumps({"assessments": []}),
        encoding="utf-8",
    )

    with pytest.raises(GradebookError):
        load_json(path)

