"""Use cases as executable examples, under ``examples/use_cases``.

Each file states the use-case issue, an acceptance criterion and a status:

- ``# status: supported``: the schema can express it, so the file must validate.
- ``# status: gap``: the schema cannot express it yet. The file uses the fields
  it would need and must fail with its ``# expected_error:``. Once the schema
  closes the gap this test fails, and the file should become ``supported``.
"""

import re
from pathlib import Path

import pytest

from .test_data import errors_for, expected_error, validator  # noqa: F401

USE_CASES = sorted(
    (Path(__file__).parent.parent / "examples" / "use_cases").glob("*.yaml")
)
STATUS = re.compile(r"^# status: (supported|gap)$", re.MULTILINE)


def status(filepath: Path) -> str:
    match = STATUS.search(filepath.read_text())
    assert match, f"{filepath.name} has no '# status: supported|gap' header"
    return match.group(1)


def test_use_cases_not_empty():
    assert USE_CASES


@pytest.mark.parametrize("filepath", USE_CASES, ids=lambda p: p.stem.split("-", 1)[1])
def test_use_case(validator, filepath):  # noqa: F811
    errors = errors_for(validator, filepath)
    if status(filepath) == "supported":
        assert errors == []
    else:
        expected = expected_error(filepath)
        assert errors, (
            f"{filepath.name} validates: the gap is closed, mark it supported"
        )
        assert any(expected in e for e in errors), (
            f"expected {expected!r}, got {errors}"
        )
