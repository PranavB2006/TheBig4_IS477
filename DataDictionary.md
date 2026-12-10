# Data dictionary

Final table: [cleaned_county_data.csv](data/processed/cleaned_county_data.csv). One row per RUCC county or county equivalent. Blank cells represent unavailable values, not zero.

| Field | Type | Definition / unit | Source |
|---|---|---|---|
| FIPS | string (5 digits) | County geographic identifier; retain leading zeros | All three |
| state | string | State or territory abbreviation | USDA RUCC |
| county | string | County or equivalent name | USDA RUCC |
| rucc_2023 | integer | Rural-Urban Continuum Code, 1–9 | USDA RUCC 2023 |
| rurality | categorical | Metropolitan (1–3), Nonmetropolitan (4–9) | Derived from RUCC |
| unemployment_rate_2023 | decimal | Annual unemployment rate, percent | USDA economic |
| median_household_income_2022 | decimal | Median household income, US dollars | USDA economic |
| diabetes_pct_2022 | decimal | Crude estimated adult diabetes prevalence, percent | CDC PLACES |
| obesity_pct_2022 | decimal | Crude estimated adult obesity prevalence, percent | CDC PLACES |

Intermediate tables use the same definitions. Correlation output contains group, predictor, outcome, pairwise nonmissing count and Pearson correlation. Quality tables report counts, reference years and plausibility checks; coverage counts are based on distinct FIPS identifiers.
