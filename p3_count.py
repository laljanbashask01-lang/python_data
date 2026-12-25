import pandas as pd

# Load data
df = pd.read_csv('Titanic-Dataset.csv', usecols=['Cabin', 'Survived'])
print(df.head())
print(df.info())

# Handle missing values
df['Cabin'].fillna('missing', inplace=True)

# Preview first character (if needed for deck analysis)
print(df['Cabin'].astype(str).str[0])

# Compute mean survival per cabin and sort by index (not .sort_values.index)
ordinal_labels = df.groupby(['Cabin'])['Survived'].mean().sort_index()
print(ordinal_labels)

# Create ordinal encoding
ordinal_labe2 = {k: i for i, k in enumerate(ordinal_labels, 0)}
print(ordinal_labe2)

# Map the labels to the dataframe
df['cabin_ord_lab'] = df['Cabin'].map(ordinal_labe2)

# Show result
print(df['cabin_ord_lab'])
