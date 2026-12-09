"""Validate integrated data and quantify completeness."""
from pathlib import Path
import pandas as pd
ROOT = Path(__file__).resolve().parent
PROCESSED = ROOT / 'data/processed'
OUT = ROOT / 'outputs'

def main():
    OUT.mkdir(exist_ok=True)
    result = pd.read_csv(PROCESSED / 'cleaned_county_data.csv', dtype={'FIPS': str})
    fields = ['rucc_2023', 'rurality', 'unemployment_rate_2023',
              'median_household_income_2022', 'diabetes_pct_2022', 'obesity_pct_2022']
    missing_columns = set(['FIPS', 'state', 'county'] + fields) - set(result.columns)
    if missing_columns:
        raise ValueError(f'Missing required columns: {sorted(missing_columns)}')
    if result.empty:
        raise ValueError('The integrated county dataset is empty')
    summary = pd.DataFrame({'field': fields, 'missing_count': [int(result[x].isna().sum()) for x in fields], 'nonmissing_count': [int(result[x].notna().sum()) for x in fields]})
    summary['total_counties'] = len(result)
    summary['missing_percent'] = (100 * summary['missing_count'] / len(result)).round(2)
    summary.to_csv(PROCESSED / 'data_quality_summary.csv', index=False)
    rows = []
    for field, low, high, year in [('rucc_2023',1,9,2023), ('unemployment_rate_2023',0,100,2023), ('median_household_income_2022',0,float('inf'),2022), ('diabetes_pct_2022',0,100,2022), ('obesity_pct_2022',0,100,2022)]:
        original = result[field]
        s = pd.to_numeric(original, errors='coerce')
        result[field] = s
        rows.append(dict(field=field, reference_year=year, missing=int(original.isna().sum()), out_of_range=int((s.notna() & ~s.between(low,high)).sum()), minimum=s.min(), maximum=s.max(), nonnumeric=int((original.notna() & s.isna()).sum())))
    pd.DataFrame(rows).to_csv(OUT / 'post_integration_quality.csv', index=False)
    required = [r['field'] for r in rows]
    complete = result[required].notna().all(axis=1).sum()
    expected = result.rucc_2023.map(lambda x: 'Metropolitan' if 1 <= x <= 3 else ('Nonmetropolitan' if 4 <= x <= 9 else None))
    validation = dict(total=len(result), complete=int(complete), complete_percent=100*complete/len(result), duplicate_fips=int(result.FIPS.duplicated().sum()), invalid_fips=int((~result.FIPS.str.fullmatch(r'\d{5}',na=False)).sum()), rurality_mismatch=int((expected.fillna('missing') != result.rurality.fillna('missing')).sum()), invalid_rucc=int((~result.rucc_2023.isin(range(1, 10))).sum()), nonnumeric=sum(row['nonnumeric'] for row in rows), out_of_range=sum(row['out_of_range'] for row in rows))
    pd.DataFrame([validation]).to_csv(OUT / 'validation.csv', index=False)
    failures = {name: validation[name] for name in ['duplicate_fips', 'invalid_fips', 'rurality_mismatch', 'invalid_rucc', 'nonnumeric', 'out_of_range'] if validation[name]}
    if failures:
        raise ValueError(f'County data validation failed: {failures}')
    print(f'Validated {len(result):,} records; {complete:,} complete ({validation["complete_percent"]:.2f}%).')

if __name__ == '__main__':
    main()
