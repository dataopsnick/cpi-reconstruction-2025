import pandas as pd
# 1. Load the entire file
# If the file is space-separated (aligned columns) instead of tabs, change sep='\t' to sep='\s+'
df = pd.read_csv('cu.data.0.Current', sep='\t')

# 2. Filter for years 2024 and 2025
# This assumes the 'year' column is read as integers. 
# If it is read as text, use strings: .isin(['2024', '2025'])
filtered_df = df[df['year'].isin([2024, 2025])]

# 3. Save to a new TSV file
filtered_df.to_csv('output_2024_2025.tsv', sep='\t', index=False)

print(f"Saved {len(filtered_df)} rows to output_2024_2025.tsv")
