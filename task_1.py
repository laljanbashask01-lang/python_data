import pandas as pd

# Load Excel file
df = pd.read_excel('USALID34_DEV_AM2000DEV.xlsx')

# Drop rows where all values are NaN (empty)
df_cleaned = df.dropna(how='all')

# Save to a new Excel file
df_cleaned.to_excel('New_USALID34_DEV_AM2000DEV.xlsx', index=False)
