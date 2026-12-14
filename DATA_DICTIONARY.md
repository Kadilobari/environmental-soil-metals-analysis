# Data dictionary

## Tidy analysis data
- `sample_id`: source workbook sample identifier.
- `group`: Yard soils, Site soils, or Cemetery soils.
- `element`: element label from the source workbook.
- `concentration_mg_kg`: measured soil concentration in mg/kg.

## Exposure parameter template
All values are intentionally blank. Each completed value must be supported by a documented receptor scenario and citation.
- `soil_ingestion_rate_mg_day`: incidental soil ingestion rate.
- `exposure_frequency_days_year`: exposure days per year.
- `exposure_duration_years`: duration of exposure.
- `body_weight_kg`: receptor body weight.
- `fraction_from_contaminated_source`: fraction of ingested soil attributable to the sampled source.
- `source_citation`: source supporting the selected parameter.

## Toxicity template
- `oral_RfD_mg_kg_day`: oral reference dose.
- `oral_CSF_per_mg_kg_day`: oral cancer slope factor.
- `chemical_species`: chemical identity/speciation to which the value applies.
- `source_database`, `source_url`, `assessment_date`: provenance of toxicity value.
