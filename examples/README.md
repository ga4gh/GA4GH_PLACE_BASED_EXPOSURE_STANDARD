# Examples of using exposure-linkage

- [`cohort_metadata.yaml`](cohort_metadata.yaml): a valid submission for one cohort with two exposure variables.
- [`cohort_metadata_with_errors.yaml`](cohort_metadata_with_errors.yaml): the same kind of record with four common mistakes, each listed in its header.

`just example-pipeline` validates both with `ga4gh-exposure-linkage` (the second one fails on purpose) and converts the valid one to JSON and JSON-LD in `output/`.

The command `just test` creates different representations of the data in [tests/data](../tests/data/) and writes them to the subfolder `output`.
It also generates a markdown documentation of the examples which is not very useful in its current form.
Hence, the `output` sub-folder is git-ignored.
