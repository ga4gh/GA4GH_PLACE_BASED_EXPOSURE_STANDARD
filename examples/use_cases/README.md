# Use cases as executable examples

Each file is one acceptance criterion of a use case labelled
[`use-case`](https://github.com/ga4gh/GA4GH_PLACE_BASED_EXPOSURE_STANDARD/issues?q=is%3Aissue+label%3Ause-case).
Its header gives the issue, the criterion and a status:

- `supported`: the schema can express it and the file validates.
- `gap`: the schema cannot express it yet. The file uses the fields it would
  need (proposals, not decisions) and fails with the error in its
  `# expected_error:` line.

`tests/test_use_cases.py` checks both. When a schema change closes a gap, the test
fails and the file should be marked `supported`. `just use-cases` validates all
files and prints the errors, so it exits non-zero while any gap is open.

| Issue | Criterion | Status | File |
|---|---|---|---|
| #1 sociodemographic data in clinical genomics | area deprivation index linked by postal code | supported | `uc01-area_deprivation_canada` |
| #1 | variable points to an NIH Common Data Element | gap | `uc01-common_data_element` |
| #2 data-linkage centre (UK LLC) | one dataset linked to several cohorts, DOI per nation | supported | `uc02-one_dataset_many_cohorts` |
| #2 | linking organisation and permission window | gap | `uc02-linkage_permission` |
| #2 | each DOI states the nation and resolution it covers | gap | `uc02-citation_per_nation` |
| #3 returning results ("data out") | aggregate results returned, audience, disclosure control | gap | `uc03-results_returned` |
| #6 wastewater catchment exposures | heavy metal per catchment linked by address | supported (workarounds) | `uc06-wastewater_catchment` |
| #6 | catchment as a spatial resolution type | gap | `uc06-catchment_resolution` |
| #6 | population-level dataset without a cohort | gap | `uc06-population_level` |
| #7 cohorts that can link to a dataset | dated list of linkable cohorts on the dataset | gap | `uc07-linkable_cohorts` |

File names are prefixed with `ExposureLinkageCollection-`. All values are placeholders.
