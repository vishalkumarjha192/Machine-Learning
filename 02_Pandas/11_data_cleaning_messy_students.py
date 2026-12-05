
import pandas as pd
import numpy as np

# Step 1: Create messy dataset
data = {
    "Name": [
        " Rahul ", "Priya", "Aman",
        "Rahul ", "Neha", "Karan"
    ],
    "Age": [20, 19, 21, 20, np.nan, 22],
    "Marks": [85, np.nan, 90, 85, 78, "88"],
    "Department": [
        "CSE", "cse", "ECE",
        "CSE", " ECE ", "me"
    ]
}

df = pd.DataFrame(data)

print("Original Dataset:")
print(df)

# Step 2: Clean text
df["Name"] = df["Name"].str.strip().str.title()

df["Department"] = (
    df["Department"].str.strip().str.upper()
)

# Step 3: Convert data types
df["Marks"] = pd.to_numeric(
    df["Marks"], errors="coerce"
)

df["Age"] = pd.to_numeric(
    df["Age"], errors="coerce"
)

# Step 4: Fill missing values
df["Marks"] = df["Marks"].fillna(
    df["Marks"].median()
)

df["Age"] = df["Age"].fillna(
    df["Age"].median()
)

# Step 5: Remove duplicates
df = df.drop_duplicates()

# Step 6: Reset row index
df = df.reset_index(drop=True)

# Step 7: Verify cleaned dataset
print("\nCleaned Dataset:")
print(df)

print("\nMissing Values:")
print(df.isnull().sum())

print("\nData Types:")
print(df.dtypes)

print("\nDuplicate Rows:", df.duplicated().sum())

df.to_csv("11_output_cleaned_students.csv",index=False)