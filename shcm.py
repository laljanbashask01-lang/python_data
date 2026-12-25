import pandas as pd

file_path = r"C:\Users\lsk\Downloads\Final_SHCM.csv"

df = pd.read_csv(file_path)

# Clean column names
df.columns = df.columns.str.strip()

# Remove rows that exactly match column headers
df = df[~(df.astype(str).apply(lambda row: all(row.values == df.columns), axis=1))]

# Save cleaned file
output_path = r"C:\Users\lsk\Downloads\Final_SHCM_Clean.xlsx"
df.to_excel(output_path, index=False)

print("✅ Done! Duplicate headers removed properly.")