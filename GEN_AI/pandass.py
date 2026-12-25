# =========================================================
# COMPLETE PANDAS MASTER PROGRAM
# Covers Most Important Pandas Built-in Methods
# =========================================================

import pandas as pd
import numpy as np

# =========================================================
# 1. CREATE BIG DATASET
# =========================================================

data = {
    "EmpID":[101,102,103,104,105,106,107,108,109,110],
    
    "Name":[
        "Amit",
        "Sara",
        "John",
        "Priya",
        "David",
        "Sara",
        "Kiran",
        "Anu",
        "Rahul",
        "John"
    ],
    
    "Department":[
        "IT",
        "HR",
        "Finance",
        "IT",
        "HR",
        "HR",
        "Finance",
        "IT",
        "Finance",
        "IT"
    ],
    
    "Age":[
        25,
        30,
        np.nan,
        28,
        35,
        30,
        29,
        24,
        31,
        27
    ],
    
    "Salary":[
        50000,
        60000,
        70000,
        55000,
        np.nan,
        60000,
        72000,
        48000,
        68000,
        55000
    ],
    
    "City":[
        "Hyderabad",
        "Delhi",
        "Mumbai",
        "Hyderabad",
        "Chennai",
        "Delhi",
        "Mumbai",
        "Hyderabad",
        "Pune",
        "Hyderabad"
    ],
    
    "JoiningDate":[
        "2021-01-10",
        "2020-05-15",
        "2019-07-01",
        "2022-02-20",
        "2018-11-25",
        "2020-05-15",
        "2021-09-10",
        "2023-01-01",
        "2017-08-18",
        "2022-02-20"
    ]
}

df = pd.DataFrame(data)

print("\n=========== ORIGINAL DATA ===========")
print(df)

# =========================================================
# 2. BASIC METHODS
# =========================================================

print("\n=========== HEAD ===========")
print(df.head())

print("\n=========== TAIL ===========")
print(df.tail())

print("\n=========== SHAPE ===========")
print(df.shape)

print("\n=========== COLUMNS ===========")
print(df.columns)

print("\n=========== INDEX ===========")
print(df.index)

print("\n=========== INFO ===========")
print(df.info())

print("\n=========== DESCRIBE ===========")
print(df.describe())

# =========================================================
# 3. SELECTING COLUMNS
# =========================================================

print("\n=========== SINGLE COLUMN ===========")
print(df["Name"])

print("\n=========== MULTIPLE COLUMNS ===========")
print(df[["Name", "Salary"]])

# =========================================================
# 4. LOC AND ILOC
# =========================================================

print("\n=========== LOC ===========")
print(df.loc[0])

print("\n=========== LOC RANGE ===========")
print(df.loc[0:3])

print("\n=========== ILOC ===========")
print(df.iloc[0])

print("\n=========== ILOC RANGE ===========")
print(df.iloc[0:5])

# =========================================================
# 5. FILTERING
# =========================================================

print("\n=========== AGE > 28 ===========")
print(df[df["Age"] > 28])

print("\n=========== MULTIPLE CONDITIONS ===========")
print(df[
    (df["Department"] == "IT") &
    (df["Salary"] > 50000)
])

print("\n=========== ISIN ===========")
print(df[df["City"].isin(["Delhi", "Mumbai"])])

# =========================================================
# 6. NULL VALUES
# =========================================================

print("\n=========== NULL VALUES ===========")
print(df.isnull())

print("\n=========== NULL COUNT ===========")
print(df.isnull().sum())

# Fill null values

df["Age"].fillna(df["Age"].mean(), inplace=True)
df["Salary"].fillna(df["Salary"].mean(), inplace=True)

print("\n=========== AFTER FILLNA ===========")
print(df)

# =========================================================
# 7. ADDING NEW COLUMNS
# =========================================================

df["Bonus"] = df["Salary"] * 0.10

print("\n=========== BONUS COLUMN ===========")
print(df)

# =========================================================
# 8. APPLY AND LAMBDA
# =========================================================

df["SalaryAfterBonus"] = df["Salary"].apply(
    lambda x: x + (x * 0.10)
)

print("\n=========== APPLY LAMBDA ===========")
print(df)

# =========================================================
# 9. STRING METHODS
# =========================================================

df["UpperName"] = df["Name"].str.upper()

print("\n=========== UPPERCASE NAMES ===========")
print(df["UpperName"])

print("\n=========== NAMES CONTAINING 'a' ===========")
print(df[df["Name"].str.contains("a", case=False)])

# =========================================================
# 10. DATETIME METHODS
# =========================================================

df["JoiningDate"] = pd.to_datetime(df["JoiningDate"])

df["JoinYear"] = df["JoiningDate"].dt.year
df["JoinMonth"] = df["JoiningDate"].dt.month

print("\n=========== DATETIME EXTRACTION ===========")
print(df[["JoiningDate", "JoinYear", "JoinMonth"]])

# =========================================================
# 11. SORTING
# =========================================================

print("\n=========== SORT BY SALARY ===========")
print(df.sort_values("Salary"))

print("\n=========== SORT DESCENDING ===========")
print(df.sort_values("Salary", ascending=False))

# =========================================================
# 12. GROUPBY
# =========================================================

print("\n=========== GROUPBY DEPARTMENT AVG SALARY ===========")

group = df.groupby("Department")["Salary"].mean()

print(group)

# =========================================================
# 13. MULTIPLE AGGREGATIONS
# =========================================================

print("\n=========== MULTIPLE AGGREGATIONS ===========")

agg = df.groupby("Department").agg({
    "Salary":["mean", "max", "min"],
    "Age":["mean", "max"]
})

print(agg)

# =========================================================
# 14. UNIQUE VALUES
# =========================================================

print("\n=========== UNIQUE DEPARTMENTS ===========")
print(df["Department"].unique())

# =========================================================
# 15. VALUE COUNTS
# =========================================================

print("\n=========== VALUE COUNTS ===========")
print(df["Department"].value_counts())

# =========================================================
# 16. DUPLICATES
# =========================================================

print("\n=========== DUPLICATES ===========")
print(df.duplicated())

print("\n=========== REMOVE DUPLICATES ===========")
df_no_duplicates = df.drop_duplicates()

print(df_no_duplicates)

# =========================================================
# 17. UPDATE VALUES
# =========================================================

df.loc[0, "Salary"] = 52000

print("\n=========== UPDATED SALARY ===========")
print(df)

# =========================================================
# 18. DROP COLUMN
# =========================================================

temp_df = df.drop("Bonus", axis=1)

print("\n=========== DROP BONUS COLUMN ===========")
print(temp_df.columns)

# =========================================================
# 19. PIVOT TABLE
# =========================================================

print("\n=========== PIVOT TABLE ===========")

pivot = pd.pivot_table(
    df,
    values="Salary",
    index="Department",
    aggfunc="mean"
)

print(pivot)

# =========================================================
# 20. MERGE
# =========================================================

extra_data = pd.DataFrame({
    "EmpID":[101,102,103,104],
    "Performance":["A","B","A","C"]
})

merged = pd.merge(df, extra_data, on="EmpID")

print("\n=========== MERGED DATA ===========")
print(merged)

# =========================================================
# 21. CONCAT
# =========================================================

new_rows = pd.DataFrame({
    "EmpID":[111,112],
    "Name":["Ravi","Sneha"],
    "Department":["IT","HR"],
    "Age":[26,29],
    "Salary":[58000,61000],
    "City":["Pune","Delhi"],
    "JoiningDate":["2024-01-01","2024-02-01"]
})

concat_df = pd.concat([df, new_rows])

print("\n=========== CONCAT DATA ===========")
print(concat_df)

# =========================================================
# 22. QUERY METHOD
# =========================================================

print("\n=========== QUERY METHOD ===========")

print(df.query("Salary > 60000"))

# =========================================================
# 23. SAMPLE
# =========================================================

print("\n=========== RANDOM SAMPLE ===========")
print(df.sample(3))

# =========================================================
# 24. N-LARGEST
# =========================================================

print("\n=========== TOP 3 SALARIES ===========")
print(df.nlargest(3, "Salary"))

# =========================================================
# 25. N-SMALLEST
# =========================================================

print("\n=========== LOWEST 3 SALARIES ===========")
print(df.nsmallest(3, "Salary"))

# =========================================================
# 26. RENAME COLUMNS
# =========================================================

renamed_df = df.rename(columns={
    "Salary":"MonthlySalary"
})

print("\n=========== RENAME COLUMN ===========")
print(renamed_df.columns)

# =========================================================
# 27. ASTYPE
# =========================================================

df["Age"] = df["Age"].astype(int)

print("\n=========== CHANGE DATATYPE ===========")
print(df.dtypes)

# =========================================================
# 28. EXPORT FILES
# =========================================================

# df.to_csv("employees_output.csv", index=False)
# df.to_excel("employees_output.xlsx", index=False)

print("\n=========== EXPORT COMPLETED ===========")

# =========================================================
# 29. FINAL CLEAN DATA
# =========================================================

print("\n=========== FINAL DATAFRAME ===========")
print(df)

# =========================================================
# END OF COMPLETE PANDAS PROGRAM
# =========================================================