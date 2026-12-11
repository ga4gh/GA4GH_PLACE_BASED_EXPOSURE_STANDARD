## Add your own just recipes here. This is imported by the main justfile.

# Overriding recipes from the root justfile by adding a recipe with the same
# name in this file is not possible until a known issue in just is fixed,
# https://github.com/casey/just/issues/2540

# Generate a single self-contained merged LinkML YAML with all imports resolved
[group('model development - extended')]
gen-merged-schema:
  mkdir -p {{dest}}/linkml
  uv run gen-linkml --mergeimports -o {{dest}}/linkml/{{schema_name}}.merged.linkml.yaml {{source_schema_path}}

# Validate one or more metadata files (YAML or JSON) against the schema
[group('model development')]
validate +files:
  uv run ga4gh-exposure-linkage validate {{files}}

# Example pipeline: validate a submission, show a failing one, convert to JSON and JSON-LD
[group('model development - extended')]
example-pipeline: _ensure_examples_output
  uv run ga4gh-exposure-linkage validate examples/cohort_metadata.yaml
  -uv run ga4gh-exposure-linkage validate examples/cohort_metadata_with_errors.yaml
  uv run ga4gh-exposure-linkage convert -t json -o examples/output/cohort_metadata.json examples/cohort_metadata.yaml
  uv run ga4gh-exposure-linkage convert -t json-ld -o examples/output/cohort_metadata.jsonld examples/cohort_metadata.yaml
