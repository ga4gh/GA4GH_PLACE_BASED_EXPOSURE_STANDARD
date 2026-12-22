# GA4GH Place-Based Exposure Metadata Standard

Repository for the GA4GH Human Exposome Data Standards Working Group.

## Scope

Environmental exposures such as air pollution, diet, physical activity, and social stress can influence the onset of disease. These effects often accumulate slowly over time and can depend on multiple factors such as lifestyle, occupation, and living conditions. Currently, environmental data is captured in different ways by research groups internationally, making it hard to compare or combine this information.

[The Human Exposome Data Standards Study Group](https://www.ga4gh.org/product/human-exposome-data-standards/) is working to solve a big problem in global health research: there are not yet consistent, shared ways to describe how the environment affects human health — especially over long periods of time and across different populations.

## Documentation

Find out more about the aims of the Human Exposome Data Standards Group here: https://doi.org/10.5281/zenodo.21877291

We are creating a machine-readable *Place-Based Exposures Metadata Schema*, written in
[LinkML](https://linkml.io). Each **record** describes one exposure variable linked to one
cohort. Generated schema documentation is published with the project website
(`just testdoc` serves it locally).

## Repository layout

```
src/exposure_linkage/schema/exposure_linkage.yaml   # LinkML source - edit this file only
src/exposure_linkage/datamodel/                     # generated Python datamodels (dataclasses, pydantic)
tests/data/valid/                                   # examples that MUST pass validation
tests/data/invalid/                                 # examples that MUST fail, one error each
tests/data/problem/invalid/                         # rules stated in the schema, not yet enforced
tests/test_data.py                                  # conformance tests over tests/data
project/                                            # other generated artefacts (git-ignored)
docs/                                               # mkdocs site; docs/elements is generated
```

Released artefacts (merged LinkML YAML and JSON Schema) are generated into `docs/schema/`
by `just gen-doc` and published with the website.

## Place-based Exposures MetaData Schema (draft 0.1.0)

This is the first version of the standard (GA4GH maturity: *Draft*). The source of truth
is the spreadsheet "Implementation 1 - GA4GH Metadata Schema": its fields, tiers, allowed
values and descriptions are in the schema, and titles of schema elements keep the
spreadsheet field names. The schema contains both *Core* and *Recommended* elements.
When appropriate, the schema advises on what existing ontologies are required.

Where the spreadsheet gives a list of examples, the schema has a code for each of them
plus `OTHER`, which needs a text in the matching `*_other` field.

| Field | Machine-readable form | Why |
|---|---|---|
| Cohort / Study Name | `cohort.name` + `cohort.acronym` | No parsing of "Name (ACR)" |
| Country of data collection | `cohort.collection_countries[]` (ISO 3166-1 enum) | Rejects invalid codes such as `UK` |
| Exposure Domain | `exposure.domain` enum + `domain_other` | "Other (specify)" becomes a required field |
| Exposure Variable Name | `exposure.name` | |
| Ontology / Taxonomy Term ID | `exposure.ontology_terms[]` as CURIEs (`INCHIKEY:`, `CHEBI:`, `DTXSID:`, `ENVO:`...) | Resolvable identifiers; leave out instead of "N/A" |
| Origin of the data | `source_data.origin` enum + `origin_other` | Also `REANALYSIS` (e.g. ERA5) |
| Model / Dataset Name and Version | `dataset_name` + `dataset_version` (+ `dataset_version_date`) | Separate fields |
| Data Source Citation / URL | `citations[]` with `doi`, `url`, `accessed`, `text`, `used_for_linkage` (recommended) | Replaces semicolon lists and the `*` marker |
| Geographic Coverage | `geographic_coverage.scope` + `regions[]` (ISO 3166-1/-2) + `description` | `EU27` and `GLOBAL` as explicit scopes |
| Spatial Resolution | `spatial_resolution.type` + `cell_width`/`cell_height` or `admin_unit_*` + `type_other` | Numbers instead of "100 m × 100 m" strings |
| Date Coverage - Start / End | `temporal_coverage.start`/`end` (ISO 8601 partial dates, or `Ongoing` for the end) + `last_updated` | |
| Temporal Resolution | enum + `update_frequency` (e.g. "every 5 years") + `temporal_resolution_other` | |
| Validation Status | `validation_metrics[]`: `{metric, validation_design, validation_design_other, value, unit}` | Metrics can be queried and compared across cohorts |
| Uncertainty | `uncertainty[]`: `{type, value, lower, upper, unit, carried_to_participant_level}` | One entry per form, e.g. SD and 95% interval |
| Unit of Measure | non-empty text, UCUM preferred (`ug/m3`, `[ppb]`, `Cel`...), `N/A` for categorical | |
| Spatial Linkage Unit | enum + `centroid_weighting` + `centroid_areal_unit` + `population_dataset` | "(specify type)" becomes conditional required fields |
| Spatial Linkage Operation | enum + `buffer_radii_m[]`, `network_*`, `kernel_*`, `intersection_min_overlap_pct` | |
| Geocoding Precision | enum + `geocoding_mixed_breakdown` | |
| Summary Statistic / Aggregation | `aggregation[]` (temporal and spatial) + `aggregation_years`, `aggregation_percentile` | Buffer geometry is recorded once, under linkage |
| Buffer Distance | `buffer_radii_m[]` (numeric metres) | |
| Missing Data / Coverage | `participant_coverage_pct` (0-100) + `coverage_unit` + `study_area_coverage_pct` + `coverage_assessed` | |
| Exposure Window | `exposure_window[]` + `exposure_window_years`, `trimesters`, `exposure_window_detail` | Several windows can be listed |
| Residential History | enum + `residential_history_detail` | |
| Linkage Date | `linkage_date` (ISO date) | |
| Geocoding Database Version | `geocoder` + `relinkages[]` `{date, reason}` | |
| Creator(s) | `creators[]`: `{name, email, orcid, role}`, `email` required | ORCID gives a persistent identity |

**Tiers.** CORE fields are `required: true`. Recommended fields carry LinkML's
`recommended: true`; LinkML tooling reports them as warnings, and JSON Schema ignores them.
[`ExposureLinkageCollection-minimal_core.yaml`](tests/data/valid/ExposureLinkageCollection-minimal_core.yaml)
is the smallest valid record, using CORE fields only.

**Questionnaire data.** For `origin = QUESTIONNAIRE` there is no separate linkage step, so
`spatial_linkage_unit`, `operation` and `aggregation` can be `NOT_APPLICABLE`
([example](tests/data/valid/ExposureLinkageCollection-questionnaire_noise.yaml)).
`NOT_APPLICABLE` is not allowed for any other origin.

**Text fields.** Required text fields (cohort name and acronym, exposure name, unit,
dataset name and version, relinkage reason) must not be empty.

## Conditional rules enforced

| If... | ...then required |
|---|---|
| `domain`, `origin`, spatial resolution `type`, `temporal_resolution`, `metric`, `validation_design`, uncertainty `type`, `geocoding_precision` or `residential_history` is `OTHER` | the matching `*_other` field |
| `end = Ongoing` | `last_updated` |
| a citation | at least one of `doi`, `url`, `text` |
| a citation with a `url` | `accessed` |
| `scope = COUNTRIES_OR_REGIONS` | `regions` |
| spatial resolution is `GRID_METRIC` or `GRID_DEGREE` | `cell_width`, `cell_height` |
| spatial resolution is `ADMINISTRATIVE_UNIT` | `admin_unit_name` |
| `temporal_resolution = PERIODIC_UPDATE` | `update_frequency` |
| `metric = R2` | `validation_design` |
| `metric` is `RMSE` or `MEAN_BIAS` | `unit` |
| uncertainty `type = SD_PER_UNIT` | `value`, `unit` |
| uncertainty `type = PREDICTION_INTERVAL_95` | `lower`, `upper`, `unit` |
| `spatial_linkage_unit` is a postcode, census tract, LSOA or municipality centroid | `centroid_weighting` (geometric or population-weighted) |
| `spatial_linkage_unit = POPULATION_WEIGHTED_CENTROID` | `centroid_areal_unit`, `population_dataset` |
| `spatial_linkage_unit = AREA_WEIGHTED_CENTROID` | `centroid_areal_unit` |
| `centroid_weighting = POPULATION_WEIGHTED` | `population_dataset` |
| `operation = CIRCULAR_BUFFER` | `buffer_radii_m` |
| `operation = NETWORK_BUFFER` | `network_mode`, and `network_distance_m` or `network_time_min` |
| `operation = INTERSECTION` | `intersection_min_overlap_pct` |
| `operation = KERNEL_DENSITY_WEIGHTED` | `kernel_bandwidth_m`, `kernel_grid_resolution_m` |
| `geocoding_precision = MIXED` | `geocoding_mixed_breakdown` |
| `participant_coverage_pct` is given | `coverage_unit` |
| `residential_history = PARTIAL_HISTORY` | `residential_history_detail` |
| `spatial_linkage_unit` or `operation` is `NOT_APPLICABLE` | `origin = QUESTIONNAIRE` |

Every rule has a counter-example in [`tests/data/invalid/`](tests/data/invalid/) that
breaks exactly that rule, and declares the error it must raise. Together with the valid
examples, these form the conformance suite run by `just test`.

These rules are stated in the slot descriptions but **not yet enforced**:

| If... | ...then required |
|---|---|
| `aggregation` includes `MULTI_YEAR_MEAN` | `aggregation_years` |
| `aggregation` includes `PERCENTILE` | `aggregation_percentile` |
| `aggregation` includes `MEAN_WITHIN_CIRCULAR_BUFFER` | `buffer_radii_m` |
| `aggregation` includes `MEAN_WITHIN_NETWORK_BUFFER` | `network_mode`, and `network_distance_m` or `network_time_min` |
| `aggregation` includes `KERNEL_DENSITY_WEIGHTED_AVERAGE` | `kernel_bandwidth_m`, `kernel_grid_resolution_m` |
| `aggregation` includes `NOT_APPLICABLE` | `origin = QUESTIONNAIRE`, and no other aggregation value |
| `exposure_window` includes `N_YEARS_BEFORE_INDEX` | `exposure_window_years` |
| `exposure_window` includes `PRENATAL` | `trimesters` |
| `exposure_window` includes `CRITICAL_WINDOW` | `exposure_window_detail` |
| `aggregation` or `exposure_window` includes `OTHER` | the matching `*_other` field |

`aggregation` and `exposure_window` are lists. A rule on one value of a list needs
`has_member` in the precondition, which LinkML's JSON Schema generator drops, so the rule
would apply to every record. Their counter-examples live in
[`tests/data/problem/invalid/`](tests/data/problem/invalid/) as expected failures until
that is fixed.

## Validating a submission

Requires [uv](https://docs.astral.sh/uv/) and [just](https://just.systems/).

```bash
just install
just validate my_cohort_metadata.yaml
```

Without `just`: `uv run linkml-validate -s src/exposure_linkage/schema/exposure_linkage.yaml -C ExposureLinkageCollection my_cohort_metadata.yaml`.
Any JSON Schema 2020-12 validator can also use the published `exposure_linkage.schema.json`.

YAML pitfalls: YAML 1.1 parsers convert some unquoted values. Quote them in data files:

- country codes: `["NO"]`, not `[NO]`. Unquoted `NO` (Norway) is read as boolean `false`.
- dates: `"2021-06-01"`, not `2021-06-01`. Unquoted dates become date objects and fail
  the string check.

Submitting JSON avoids both.

## Development

```bash
just install      # install dependencies
just test         # schema generation, Python datamodel, conformance tests, example run
just lint         # linkml-lint
just gen-project  # generate JSON Schema, OWL, SHACL, SQL, Java, TypeScript, ... into project/
just testdoc      # build and serve the documentation site
```

To add an example, put a `ExposureLinkageCollection-<name>.yaml` file in `tests/data/valid/`
or `tests/data/invalid/`. Invalid examples must contain exactly one error and a
`# expected_error: <message substring>` header line.

This project follows the [linkml-project-copier](https://github.com/linkml/linkml-project-copier)
template; `just update` pulls in template updates.

## Open items for the Work Stream

- Bind enum values to ontology terms (ENVO, ExO, NCIT) using LinkML `meaning:`. They are
  deliberately left unbound so that no identifiers are guessed.
- Decide whether to reuse GA4GH GKS / Phenopackets building blocks, such as an
  `OntologyClass` structure for `ontology_terms`.
- Register a persistent `w3id.org` namespace to replace the placeholder `id`.
- Confirm UCUM handling for dB(A) and other weighted noise metrics, which have no UCUM code.
- Enforce the rules on `aggregation` and `exposure_window` values in the generated JSON Schema.
