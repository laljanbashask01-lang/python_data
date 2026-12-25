import pandas as pd
from ydata_profiling import ProfileReport

# Load example data (Titanic dataset)
df = pd.read_csv('https://raw.githubusercontent.com/mwaskom/seaborn-data/master/titanic.csv')

# Create profile report
profile = ProfileReport(df, title="Titanic Data Profiling Report")

# Save to HTML file
profile.to_file("titanic_profile.html")

print("Profile report saved as titanic_profile.html")
