import requests
import pandas as pd
import io

# URL for the dataset
url = "https://datasafe-h5afbhf4gwctabaa.z01.azurefd.net/api/download/TOP/rep_tb/data"

# Fetch the dataset
print("Fetching dataset")
response = requests.get(url)
response.raise_for_status()

# Parse as Excel file
df = pd.read_excel(io.BytesIO(response.content))

# List of indicators to filter
indicators = [
    'vbcg',
    'vbcg24_35',
    'tb_mortality',
    'tb_incidence',
    'tb_incidence_m',
    'tb_mortality_f',
    'tb_mortality_m',
    'tb_incidence_f',
    'cdr',
    'tb_cough_f',
    'tb_cough_m',
    'tb_att_f',
    'tb_att_m',
    'tb_tsr',
    'drug_resistance',
    'tb_cough',
    'catacost',
    'p:n',
    'tb_att',
    'prevalence_place'
]

# Filter by indicators
print("Filtering dataset")
filtered_df = df[df['indicator_abbr'].isin(indicators)]

# Select only required columns
columns_to_keep = [
    'setting',
    'date',
    'source',
    'indicator_abbr',
    'indicator_name',
    'dimension',
    'subgroup',
    'estimate',
    'se',
    'ci_lb',
    'ci_ub',
    'population',
    'iso3',
    'indicator_scale',
    'whoreg6',
    'wbincome2025'
]

filtered_df = filtered_df[columns_to_keep]

# Save the filtered dataset
filtered_df.to_csv('filtered_tb_data.csv', index=False)
filtered_df.to_excel('filtered_tb_data.xlsx', index=False)

print(f"Complete. Saved {len(filtered_df)} records.")
