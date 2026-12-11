"""The CLI runs LinkML's validate and convert with the built-in schema and root class."""

import json
from pathlib import Path

from click.testing import CliRunner

from exposure_linkage.cli import cli

EXAMPLES = Path(__file__).parent.parent / "examples"
VALID = str(EXAMPLES / "cohort_metadata.yaml")
INVALID = str(EXAMPLES / "cohort_metadata_with_errors.yaml")


def test_validate_valid():
    result = CliRunner().invoke(cli, ["validate", VALID])
    assert result.exit_code == 0, result.output


def test_validate_invalid_is_closed():
    result = CliRunner().invoke(cli, ["validate", INVALID])
    assert result.exit_code == 1
    assert "'buffer_distance' was unexpected" in result.output


def test_convert_json():
    result = CliRunner().invoke(cli, ["convert", "-t", "json", VALID])
    assert result.exit_code == 0, result.output
    assert len(json.loads(result.output)["records"]) == 2
