"""``ga4gh-exposure-linkage``: LinkML's validate and convert commands with this schema built in.

Both subcommands are the unchanged ``linkml-validate`` and ``linkml-convert``
click commands. The group only presets ``--schema`` and ``--target-class``, so
every LinkML option still works and can override the defaults.
"""

from importlib.resources import files

import click
from linkml.converter.cli import cli as convert
from linkml.validator.cli import cli as validate

SCHEMA = str(files("exposure_linkage") / "schema" / "exposure_linkage.yaml")
DEFAULTS = {"schema": SCHEMA, "target_class": "ExposureLinkageCollection"}

cli = click.Group(
    name="ga4gh-exposure-linkage",
    help="Validate and convert GA4GH place-based exposure linkage metadata.",
    commands=[validate, convert],
    context_settings={"default_map": {"validate": DEFAULTS, "convert": DEFAULTS}},
)

if __name__ == "__main__":
    cli()
