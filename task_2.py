import pandas as pd
import re

# Load the Excel file (assuming data is in the first sheet)
df = pd.read_excel('New_USALID34_DEV_AM2000DEV.xlsx', header=None)

# Step 1: Flatten the DataFrame into one list of lines
lines = df.astype(str).apply(lambda x: ' '.join(x.dropna()), axis=1).tolist()

# Step 2: Remove rows that are empty, headers, footers, or contain only dashes
clean_lines = []
for line in lines:
    line = line.strip()
    if not line:
        continue
    if re.match(r"^-{5,}", line):  # lines of only dashes
        continue
    if any(word in line for word in ["Page", "Library", "Rel/Patch", "Installed", "Type", "GHOUSEB", "AMGDIR"]):
        continue
    clean_lines.append(line)

# Step 3: Use regex to extract structured data
data = []
for line in clean_lines:
    match = re.match(r'^(\S+)\s+(\d{1,2}/\d{1,2}/\d{2})\s+(\d+)\s+(.*)$', line)
    if match:
        patch, date, times, desc = match.groups()
        data.append([patch, date, times, desc])
    else:
        # Add continuation of description if not matched fully
        if data:
            data[-1][-1] += " " + line.strip()

# Step 4: Convert to DataFrame and save
clean_df = pd.DataFrame(data, columns=["Patch", "Date", "Times Installed", "Description"])
clean_df.to_excel("Cleaned_USALID34_Patch_Data.xlsx", index=False)

print("✅ Cleaned file saved as 'Cleaned_USALID34_Patch_Data.xlsx'")
