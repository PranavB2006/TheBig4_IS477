"""Join cleaned county datasets using FIPS."""
from pathlib import Path
import pandas as pd
ROOT = Path(__file__).resolve().parent
PROCESSED = ROOT / 'data' / 'processed'

def main():
    PROCESSED.mkdir(parents=True, exist_ok=True)
    economic, rucc, health = [pd.read_csv(ROOT / 'data' / 'cleaned' / f'{name}.csv', dtype={'FIPS': str}) for name in ['economic', 'rucc', 'health']]
    # RUCC is the county reference list. Left joins retain unmatched counties.
    result = rucc.merge(economic, on='FIPS', how='left', validate='one_to_one')
    result = result.merge(health, on='FIPS', how='left', validate='one_to_one')
    columns = ['FIPS', 'state', 'county', 'rucc_2023', 'rurality',
               'unemployment_rate_2023', 'median_household_income_2022',
               'diabetes_pct_2022', 'obesity_pct_2022']
    result = result[columns].sort_values('FIPS').reset_index(drop=True)
    result.to_csv(PROCESSED / 'cleaned_county_data.csv', index=False)
    coverage = []
    for name, frame in [('economic', economic), ('health', health)]:
        left, right = set(rucc.FIPS), set(frame.FIPS)
        coverage.append({'source': name, 'matched': len(left & right), 'reference_only': len(left-right), 'source_only': len(right-left)})
    pd.DataFrame(coverage).to_csv(PROCESSED / 'join_coverage.csv', index=False)

if __name__ == '__main__':
    main()
