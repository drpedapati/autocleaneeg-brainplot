"""007_extract_sample.py - Extract first 30 rows from parquet to CSV for verification."""

import pandas as pd

df = pd.read_parquet('exploratory/007_psd_long.parquet')
sample = df.head(30)

output_file = 'exploratory/007_psd_sample.csv'
sample.to_csv(output_file, index=False)

print(f"Extracted first 30 rows to: {output_file}")
print(f"\nSample data:")
print(sample.to_string(index=False))
