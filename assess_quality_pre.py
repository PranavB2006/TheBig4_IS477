"""Profile relevant raw records before cleaning."""
from pathlib import Path
import zipfile
import pandas as pd
ROOT = Path(__file__).resolve().parent
RAW = ROOT / 'data' / 'raw'
OUT = ROOT / 'outputs'

def main():
    OUT.mkdir(exist_ok=True)
    econ = pd.read_csv(RAW / 'USDA_Unemployment_and_Median_Household_Income.csv', encoding='latin1', dtype=str)
    rucc = pd.read_csv(RAW / 'USDA_Rural_Urban_Continuum_Codes.csv', encoding='latin1', dtype=str)
    # Read the archived snapshot directly so this check also runs on its own.
    with zipfile.ZipFile(RAW / 'CDC_County_Diabetes_and_Obesity_Levels.csv.zip') as archive:
        members = [name for name in archive.namelist()
                   if name.endswith('.csv') and not name.startswith('__MACOSX')]
        if len(members) != 1:
            raise ValueError('Expected exactly one CDC data CSV in the archive')
        with archive.open(members[0]) as source:
            health = pd.read_csv(source, encoding='latin1', dtype=str)
    specs = [('unemployment', econ, econ.Attribute.eq('Unemployment_rate_2023'), 'FIPS_Code', 'Value', 2023, 0, 100), ('income', econ, econ.Attribute.eq('Median_Household_Income_2022'), 'FIPS_Code', 'Value', 2022, 0, float('inf')), ('rucc', rucc, rucc.Attribute.eq('RUCC_2023'), 'FIPS', 'Value', 2023, 1, 9)]
    for measure in ['DIABETES', 'OBESITY']:
        specs.append((measure.lower(), health, health.Year.eq('2022') & health.MeasureId.eq(measure) & health.Data_Value_Type.eq('Crude prevalence'), 'LocationID', 'Data_Value', 2022, 0, 100))
    rows = []
    for name, full, mask, key, value, year, low, high in specs:
        df = full.loc[mask]
        ids = df[key].str.strip().str.replace(r'\.0$', '', regex=True).str.zfill(5)
        nums = pd.to_numeric(df[value].str.replace(',', '', regex=False), errors='coerce')
        rows.append(dict(field=name, source_rows=len(full), selected_rows=len(df), year=year, missing_values=int(df[value].isna().sum()), nonnumeric=int((nums.isna() & df[value].notna()).sum()), out_of_range=int((nums.notna() & ~nums.between(low, high)).sum()), raw_nonfive_digit=int((~df[key].str.fullmatch(r'\d{5}', na=False)).sum()), aggregate_ids=int(ids.str.endswith('000').sum()), duplicate_normalized_ids=int(ids.duplicated().sum()), distinct_ids=ids.nunique()))
    pd.DataFrame(rows).to_csv(OUT / 'pre_integration_quality.csv', index=False)

if __name__ == '__main__':
    main()
