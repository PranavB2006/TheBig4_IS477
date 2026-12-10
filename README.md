# TheBig4_IS477

# Economic Conditions, Rurality, and Health Outcomes Across U.S. Counties

## Contributors

- Pranav Bhongir
- Jake Adams
- Gary Mei
- Mukund Kasisomayajula

## Summary

This project looks at how economic conditions and rurality relate to health outcomes across U.S. counties. We wanted to understand whether counties with higher unemployment and lower median household income also tend to have higher diabetes and obesity rates. We also wanted to see whether these relationships differ between metropolitan and nonmetropolitan counties. These questions are important because economic conditions and geographic location may affect access to healthcare, healthy food, transportation, and other resources. However, our data do not directly measure those factors, so our analysis focuses on associations rather than causes.

We used three government datasets for this project. The CDC PLACES data provides county-level estimates of diabetes and obesity prevalence. The USDA economic data provides unemployment rates and median household income. The USDA Rural-Urban Continuum Codes provide information about whether a county is metropolitan or nonmetropolitan. Each source contributes different information that is needed to answer our questions. County FIPS codes allow us to connect the sources without relying on county names, which may be repeated across states.

Our four research questions are:

1. Do counties with higher unemployment rates tend to have higher diabetes and obesity prevalence?
2. Is median household income associated with county-level diabetes and obesity prevalence?
3. Do these relationships differ between metropolitan and nonmetropolitan counties?
4. What percentage of counties have complete data across the three sources, and how does missing information affect the analysis?

The main focus of the project is the data curation process. Before combining the data, we checked the original files for missing values, duplicate identifiers, inconsistent formats, unreasonable values, and differences in reference years. We then standardized the county identifiers, selected relevant variables, converted values to numeric formats, and reshaped the datasets. The cleaned tables were joined using FIPS codes, with the RUCC dataset serving as the reference list. We retained counties with missing information rather than removing them from the integrated dataset. This allows us to measure completeness directly.

The [final dataset](data/processed/cleaned_county_data.csv) contains 3,233 county and county-equivalent records. Of these, 3,134 have complete information across the five required numeric variables, representing 96.94% of the reference list. The analysis shows that higher household income is associated with lower diabetes and obesity prevalence. Unemployment has a positive but weaker relationship with both outcomes. Nonmetropolitan counties also have a higher average prevalence of both conditions than metropolitan counties in the available data.

Our project follows the DCC Curation Lifecycle Model by focusing on how data is collected, evaluated, organized, preserved, and reused. We began by identifying our research questions and acquiring the three datasets. We then assessed the quality of each dataset, addressed the issues through data cleaning, and integrated the datasets using county FIPS codes. After integration, we conducted another quality assessment before completing our analysis. The original datasets are stored separately from the cleaned and integrated datasets to preserve the source data. Our [automated workflow](run_all.py), [metadata file](metadata.json), and [data dictionary](DataDictionary.md) allow others to understand and reproduce our project. This approach supports the long-term accessibility and reuse of our data and results.

## Data profile

### CDC PLACES

The [original CDC snapshot](data/raw/CDC_County_Diabetes_and_Obesity_Levels.csv.zip) contains 240,886 records. It is a CSV stored inside a ZIP archive. The archive also contains a macOS metadata entry that is not part of the data. The acquisition script extracts only the CSV into a generated staging folder. The source is in long format, with multiple rows for a county representing different measures and estimate types. Relevant fields include Year, LocationID, MeasureId, Data_Value_Type, and Data_Value. We select the 2022 diabetes and obesity measures with crude prevalence estimates. Each measure has 3,145 selected records before integration. The values represent percentages, not counts of patients. Crude estimates are not adjusted to a common age distribution, so age differences may affect comparisons between counties. The [cleaned health table](data/cleaned/health.csv) contains one row per FIPS identifier with separate columns for diabetes and obesity.

### USDA economic data

The [original economic dataset](data/raw/USDA_Unemployment_and_Median_Household_Income.csv) contains 329,726 rows. Its fields include FIPS_Code, State, Area_Name, Attribute, and Value. The file contains multiple economic indicators and reference years, including national and state totals. We selected the attributes Unemployment_rate_2023 and Median_Household_Income_2022 because they relate directly to our research questions. There are 3,273 unemployment records and 3,195 income records before excluding aggregate geographic records. Unemployment is measured as a percentage and median household income is measured in dollars. These indicators have different units and should not be compared as if they were on the same scale. The [cleaned economic table](data/cleaned/economic.csv) reshapes the two attributes into separate columns. Some counties have one economic indicator but not the other.

### USDA Rural-Urban Continuum Codes

The [original RUCC dataset](data/raw/USDA_Rural_Urban_Continuum_Codes.csv) contains 9,703 rows. Its fields include FIPS, State, County_Name, Attribute, and Value. The file includes population, classification codes, and descriptions. We select the RUCC_2023 attribute, which produces 3,233 reference records. Codes 1 through 3 identify metropolitan counties, and codes 4 through 9 identify nonmetropolitan counties. The original nine-category code is preserved so future work can use more detailed classifications. The [cleaned RUCC table](data/cleaned/rucc.csv) also preserves county names and state abbreviations. This dataset provides the reference population for the joins, including county equivalents and any territories represented in the source. It is not necessarily identical to a list restricted to the 50 states.

### Organization, provenance and ethics

Our project uses a tabular storage model where each dataset is stored as a CSV file. The original datasets are stored in [data/raw](data/raw/), the individually cleaned datasets are stored in [data/cleaned](data/cleaned/), and the final integrated dataset is stored in [data/processed](data/processed/). The results of our analysis and quality assessments are stored in [outputs](outputs/).

Our [data acquisition script](acquire_data.py) retrieves any missing original datasets from an archived version of our GitHub repository. The script uses SHA-256 checksums stored in [checksums.sha256](checksums.sha256) to verify that the datasets have not changed. It also automatically extracts the CDC dataset from its ZIP file into the staging folder. This allows users to reproduce our analysis using the same versions of the datasets that we used throughout the project. The original sources are documented in our references section, although the exact original download dates were not recorded.

Our [metadata file](metadata.json) and [data dictionary](DataDictionary.md) provide additional information about the structure, sources, and variables used in our project.

All three datasets were obtained from government sources and are properly attributed in our [DataLicenses.md](DataLicenses.md) file. Federal government-created data are generally not subject to copyright in the United States, although third-party content may have additional restrictions. The software created by our team is licensed under the [MIT License](LICENSE). The data is aggregated by county and does not contain individual medical records or personally identifiable information. We also recognize that relationships found at the county level do not necessarily apply to individuals and do not establish causation.

## Data quality

We assessed accuracy, completeness, timeliness, and consistency before and after integration. The [pre-integration script](assess_quality_pre.py) produces the [raw quality report](outputs/pre_integration_quality.csv), and the [post-integration script](assess_quality_post.py) produces the [final quality report](outputs/post_integration_quality.csv), [missing-value summary](data/processed/data_quality_summary.csv), and [validation results](outputs/validation.csv).

### Accuracy

Before integration, we checked whether the selected values could be converted to numbers and whether they fell within reasonable ranges. Unemployment, diabetes, and obesity rates should be between zero and 100. Income should not be negative, and RUCC codes should be between one and nine. None of the selected records had nonnumeric or out-of-range values under these checks. After integration, unemployment ranged from 0.3% to 17.3%, household income ranged from $28,972 to $167,605, diabetes prevalence ranged from 5.1% to 26.0%, and obesity prevalence ranged from 17.6% to 52.2%. All RUCC codes were within the expected range. These checks show that the values are plausible and that the integration did not introduce obvious range errors. They do not establish that every estimate is correct. Independent validation against another source would be needed for that.

### Completeness

The selected raw records had no missing values in their value fields. However, this does not mean every county was represented in every source. The [join coverage report](data/processed/join_coverage.csv) shows that 3,221 RUCC identifiers matched the economic table and 3,144 matched the health table. Twelve reference identifiers were absent from the economic table and 89 were absent from the health table. Eight economic identifiers and one health identifier were outside the RUCC reference list. These were not added to the final table because the rurality reference defines our analysis population. The integrated table has 21 missing unemployment values, 90 missing income values, and 89 missing values for each health outcome. All RUCC values are present. Overall, 3,134 of 3,233 records are complete, or 96.94%. Missing information remains blank and is not treated as zero. The analysis uses available pairs for each correlation, so sample sizes vary by question.

### Timeliness

The health and income variables refer to 2022, while unemployment and RUCC refer to 2023. We chose these years to keep the measures relatively close in time. However, the unemployment rate is measured after the health estimates, so we cannot interpret the results as evidence that unemployment caused the earlier health outcomes. Changes in county boundaries or classifications may also affect coverage. The year is included in each numeric field name and recorded in both quality reports. The exact download dates are unknown, which limits the provenance documentation. These are historical snapshots rather than current estimates.

### Consistency

The sources use different names for county identifiers and store data in different formats. Before cleaning, 325 selected unemployment records, 326 income records, and one record for each health measure did not have five-digit identifiers in their original format. We standardized identifiers as strings and restored leading zeros. We also identified 53 unemployment and 52 income aggregate identifiers, which were excluded from county-level analysis. No duplicate normalized identifiers appeared within the selected measures. The final validation found no duplicate FIPS codes, invalid five-digit formats, or inconsistencies between RUCC and the derived rurality group. The one-to-one merge validation also prevents unexpected row multiplication. Together these results provide evidence that the integration is reasonably successful, although a valid identifier format alone cannot guarantee geographic equivalence across years.

## Data cleaning and integration

The [cleaning script](clean_data.py) addresses the issues identified in the initial quality assessment. It reads the original tables as strings so that identifiers are not accidentally converted to integers. It strips whitespace, removes a trailing decimal suffix when present, and pads FIPS codes to five characters. This prevents a county such as 01001 from failing to match a source that represents the same identifier as 1001. Numeric values are converted after removing comma separators. Unparseable values would become missing rather than being assigned an arbitrary value.

The economic table is filtered to the two attributes used in our analysis. National and state aggregate codes ending in 000 are excluded, and identifiers must contain five digits. The economic records are then pivoted to one row per county. The health table is filtered to 2022 crude prevalence for diabetes and obesity, and the measures are pivoted into two columns. The RUCC table is filtered to the 2023 classification and mapped into metropolitan and nonmetropolitan categories. Duplicate checks are performed before reshaping or joining. If unexpected duplicate identifiers are found, the scripts stop rather than silently choosing one record.

The cleaned files are [economic.csv](data/cleaned/economic.csv), [health.csv](data/cleaned/health.csv), and [rucc.csv](data/cleaned/rucc.csv). Keeping these files separate makes it possible to review each source before integration. The [integration script](integrate_data.py) uses two left joins with RUCC as the reference. First, it joins the economic data on FIPS, then it joins the health data on the same key. Both joins require one-to-one relationships. This approach retains all 3,233 reference records even when an economic or health value is unavailable. The [coverage report](data/processed/join_coverage.csv) records matched and unmatched identifiers for both sources. The final table is sorted by FIPS and saved as [cleaned_county_data.csv](data/processed/cleaned_county_data.csv).

We did not remove plausible extreme values or impute missing values. Removing counties with high prevalence could bias the analysis, while replacing missing values with zero would incorrectly suggest that the condition or economic indicator was absent. Instead, missing values are retained and the analysis reports the number of available observations. This separates the cleaning decisions from the analysis decisions and makes the effect of missing data visible.

## Findings

The [analysis script](analyze.py) produces [summary statistics](outputs/summary_statistics.csv), [correlations](outputs/correlations.csv), [rurality comparisons](outputs/rurality_comparison.csv), and five visualizations. Pearson correlations measure linear associations between variables and range from -1 to 1. All results are unweighted county-level estimates, meaning that a small county receives the same weight as a large county.

| Predictor | Diabetes correlation | Obesity correlation | Available pairs |
|---|---:|---:|---:|
| Unemployment | 0.365 | 0.178 | 3,134 |
| Median household income | -0.675 | -0.591 | 3,143 |

Unemployment has a positive relationship with both health outcomes. The relationship is stronger for diabetes than for obesity. Median household income has a stronger negative relationship with both outcomes than unemployment has a positive relationship. Counties with higher median household income generally have lower prevalence of diabetes and obesity. These results support the idea that economic conditions are associated with county health outcomes, but do not establish causation.

![Income and diabetes](outputs/figures/median_household_income_2022_vs_diabetes_pct_2022.png)

The other scatterplots show [income and obesity](outputs/figures/median_household_income_2022_vs_obesity_pct_2022.png), [unemployment and diabetes](outputs/figures/unemployment_rate_2023_vs_diabetes_pct_2022.png), and [unemployment and obesity](outputs/figures/unemployment_rate_2023_vs_obesity_pct_2022.png).

| Group | Mean diabetes (%) | Mean obesity (%) | Mean income ($) |
|---|---:|---:|---:|
| Metropolitan | 12.52 | 36.33 | 72,518 |
| Nonmetropolitan | 14.10 | 38.41 | 57,704 |

Nonmetropolitan counties have average diabetes prevalence approximately 1.57 percentage points higher and obesity prevalence approximately 2.08 points higher. Their average median household income is also about $14,814 lower. Average unemployment is similar across the groups, at approximately 3.67% and 3.68%. The unemployment-diabetes correlation is stronger in nonmetropolitan counties (0.393) than metropolitan counties (0.294). The income-diabetes correlation is also stronger in nonmetropolitan counties (-0.697 compared with -0.624). However, the income-obesity correlation is stronger in metropolitan counties (-0.598 compared with -0.547). Rurality therefore does not change every relationship in the same direction.

![Health outcomes by rurality](outputs/figures/rurality.png)

Finally, 96.94% of the reference records have complete data across the required variables. The remaining 99 records have at least one missing variable. The correlation sample sizes differ because we use pairwise available records rather than requiring every variable to be present for every comparison. This allows us to retain more information, but missingness may still affect the results if counties with missing data differ systematically from those with complete data. Overall, income shows the strongest association with the health measures in our analysis. Additional variables and methods would be needed to determine whether these relationships remain after accounting for differences in population age, healthcare access, and other factors.

We also looked at how missing data affected our results by comparing the correlations using all available records to the correlations using only the 3,134 counties with complete data. As shown in our [missing data sensitivity analysis](outputs/missing_data_sensitivity.csv), the correlations between unemployment and both health outcomes remained unchanged. The correlation between median household income and diabetes changed from -0.675 to -0.674, while the correlation between income and obesity changed from -0.591 to -0.588. These small changes suggest that removing incomplete records does not significantly change the overall relationships found in our analysis. We also documented the 99 counties with missing values in our [incomplete counties file](outputs/incomplete_counties.csv).

## Future work

One area for future work is improving the alignment of the reference years. Our health and income data refer to 2022, while unemployment and rurality refer to 2023. Using measures from the same year would make the comparisons easier to interpret. It would also be useful to collect multiple years of data to examine whether changes in economic conditions are associated with changes in health outcomes over time. This would require checking whether county boundaries and variable definitions remain consistent across releases. A longitudinal dataset would provide more information than a single cross-sectional comparison, although it would still not automatically establish causation.

Another area is improving our understanding of missing data. We measured the percentage of complete records and the number of identifiers that did not match. A future project could identify the specific counties missing from each source and compare their geographic and economic characteristics with the counties included in the analysis. This would help determine whether the missing information is concentrated in certain areas. A sensitivity analysis could compare results from complete cases with results from pairwise available observations. It would also be useful to investigate county boundary changes and create a documented geographic crosswalk when needed.

We could also expand the analysis by adding information about age, education, healthcare access, insurance coverage, and population size. These factors may help explain why health outcomes differ between counties. For example, crude diabetes prevalence may be higher in a county with an older population even if its economic conditions are similar to those of another county. Comparing age-adjusted prevalence with crude prevalence would help us understand how much of the observed pattern might be related to age. Regression analysis could then be used to examine associations while accounting for some of these additional variables. We would need to document the limitations of each new source and repeat the same quality assessment process before integration.

Our rurality analysis could also be expanded. We grouped RUCC codes into metropolitan and nonmetropolitan counties, which makes the results easier to communicate but removes some detail. The original nine-category code remains in the integrated dataset. Future analysis could compare all nine categories to see whether health outcomes vary gradually with rurality or whether particular types of counties have different patterns. Population-weighted estimates could also be compared with the unweighted county averages used here. The two approaches answer different questions, so both would need to be clearly labeled.

Finally, the project could improve provenance and automation by recording exact download dates, original release identifiers, and source-provided checksums where available. The current workflow verifies the archived input snapshots, but it does not independently verify that the snapshots are identical to the original agency downloads. Adding automated source validation and a continuous integration test would make it easier to detect future changes in data formats or dependencies. The main lesson from this project is that reliable analysis depends on understanding the structure and limitations of the data before combining it. A more complicated statistical model would not solve problems caused by incorrect geographic identifiers, inconsistent years, or undocumented missing values. Improving these aspects would make the results more useful for future research.

## Challenges

One of the main challenges was that the three datasets were organized differently. The CDC dataset has multiple measures for each county, and the economic dataset has multiple attributes and years. The RUCC dataset also includes several attributes for each geographic identifier. Joining the original tables directly would have created multiple rows for each county and could have produced incorrect results. We addressed this by selecting the relevant measures and reshaping each source before integration. The duplicate checks and one-to-one join requirements provide additional protection against this issue.

Another challenge was the formatting of county FIPS codes. Some identifiers were stored without leading zeros, which could prevent records from matching even when they represented the same county. We addressed this by reading identifiers as strings and standardizing them to five digits. The economic dataset also contains state and national aggregate records that should not be included in county-level analysis. We excluded those records before creating the cleaned economic table. This helped ensure that the analysis used the appropriate geographic level.

Missing data was another important issue. Although the selected raw value fields had no missing entries, the sources did not cover exactly the same counties. A simple inner join would have removed counties without showing how much information was lost. We used the RUCC reference list and left joins instead. This allowed us to retain the reference records and measure the missing information after integration. We then used available pairs for the correlations and reported their sample sizes. The remaining limitation is that we cannot assume the missing counties are similar to the counties with complete data.

The differences in reference years also created challenges. The variables do not all represent the same period, and the 2023 unemployment data cannot be treated as a cause of health outcomes measured in 2022. We kept the years visible in the variable names and interpreted the results as associations. County classifications and boundaries may also change, so matching identifiers does not necessarily resolve every geographic difference. These issues are important when interpreting the results and planning future work.

A final challenge was making the project reproducible. The original CDC input was stored as a ZIP archive, while the earlier cleaning script expected an uncompressed CSV. The revised acquisition stage extracts the appropriate CSV automatically and verifies the archived input files. Cleaning, integration, quality assessment, and analysis are now separate stages rather than being combined in one script. The workflow also uses paths relative to the repository and declares its dependencies. These changes reduce the need for manual steps and make the project easier to review. The earlier status report identified file organization and individual contributions as areas needing attention. Direct links in this report help readers locate the relevant artifacts, while the contribution statement below records the roles documented during the earlier milestones. Following the Milestone 3 feedback, each team member updated their assigned project artifacts and contribution documentation to improve transparency and demonstrate individual contributions to the final project.

## Reproducing

Use Python 3.13 (tested with 3.13.5) or a compatible version and run the following commands from the repository root. The exact package versions used are listed in [requirements.txt](requirements.txt).

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python run_all.py
```

On Windows PowerShell, activate using `.venv\Scripts\Activate.ps1` instead. The workflow uses the committed raw snapshots by default, so no network connection is needed once dependencies are installed. If a raw snapshot is missing, acquisition attempts to download it from the original repository revision and verifies its checksum. We tested the data acquisition script using a fresh clone of our GitHub repository without the original datasets present. All three datasets were successfully retrieved and verified using their SHA-256 checksums. This confirms that users can recover the original datasets if they are missing. The stages are [acquisition](acquire_data.py), [initial quality assessment](assess_quality_pre.py), [cleaning](clean_data.py), [integration](integrate_data.py), [final quality assessment](assess_quality_post.py), and [analysis](analyze.py). The generated staging folder is excluded from Git. The original [project plan](ProjectPlan.md) and [status report](StatusReport.md) provide earlier project history.

We also tested the entire automated workflow using a fresh clone of our GitHub repository and a newly created Python virtual environment. All required packages were successfully installed and the workflow ran without errors. The integrated dataset contained 3,233 records, of which 3,134 were complete, resulting in a completeness rate of 96.94%. These results matched our original analysis and demonstrate that our project is reproducible.

## Individual contributions

Pranav Bhongir: Worked on the final project documentation, interpretation of the analysis results, and discussion of the findings. Updated the README to address the project requirements and incorporate feedback from previous milestones.

Jake Adams: Worked on data acquisition, dataset documentation, and data integrity verification using SHA-256 checksums. Updated the dataset references and added direct links to the relevant project artifacts following the Milestone 3 feedback.

Mukund Kasisomayajula: Worked on data cleaning, integration, and workflow automation. Helped standardize the datasets, integrate them using county FIPS codes, and ensure that the workflow could run from data acquisition through analysis.

Gary Mei: Worked on the pre-integration and post-integration data quality assessments, validation of the integrated dataset, and metadata documentation. Helped evaluate the accuracy, completeness, timeliness, and consistency of the datasets.

All four team members contributed to the final project and individually committed their work to the shared GitHub repository. The team also worked together to address the feedback received from previous milestones and ensure that the final project was well documented and reproducible.

## References

- Centers for Disease Control and Prevention. PLACES: Local Data for Better Health, county data. [Source](https://data.cdc.gov/500-Cities-Places/PLACES-Local-Data-for-Better-Health-County-Data-20/fu4u-a9bh). 2022 measures used.
- USDA Economic Research Service. County-level data sets. [Source](https://www.ers.usda.gov/data-products/county-level-data-sets/county-level-data-sets-download-data). 2022 income and 2023 unemployment used.
- USDA Economic Research Service. 2023 Rural-Urban Continuum Codes. [Source](https://www.ers.usda.gov/data-products/rural-urban-continuum-codes).
- Python Software Foundation. Python. [Documentation](https://docs.python.org/3/).
- pandas development team. pandas 2.2.3. [Documentation](https://pandas.pydata.org/docs/).
- NumPy developers. NumPy 2.3.5. [Documentation](https://numpy.org/doc/).
- Matplotlib development team. Matplotlib 3.10.8. [Documentation](https://matplotlib.org/stable/).
- Schema.org. Dataset metadata vocabulary. [Specification](https://schema.org/Dataset).
- Software license: [MIT License](LICENSE). Data rights and attribution: [DataLicenses.md](DataLicenses.md).
