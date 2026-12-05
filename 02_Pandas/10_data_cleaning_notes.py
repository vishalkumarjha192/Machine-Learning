
import pandas as pd
import numpy as np

data = {
    "Name": [" Rahul ", "Priya", "Aman", "Rahul ", "Neha", None],
    "Age": [20, 19, 21, 20, None, 22],
    "Marks": [85, np.nan, 90, 85, 78, "88"],
    "Department": ["CSE", "cse", "ECE", "CSE", " ECE ", "ME"]
}

df = pd.DataFrame(data)

# print(df)
# print("\nData Types:")
# print(df.dtypes)


# # Missing Values detect
# print(df.isnull())

# # Har column mein missing values count karna
# print(df.isnull().sum())

# # Total missing values
# print(df.isnull().sum().sum())


# # opposite of missing values
# print(df.notnull())
# print(df.notna())


# # Missing values wali rows remove karna
# clean_df=df.dropna()
# print(clean_df)


# # Missing values wale columns remove karna
# clean_df=df.dropna(axis=1)
# print(clean_df)



# # Specific column check karna — subset
# clean_df = df.dropna(subset=["Marks"])
# print(clean_df)




# # how parameter
# df.dropna(how="any")  # Any missing value: remove row
# df.dropna(how="all")  # All values missing: remove row



# # thresh parameter
# df.dropna(thresh=3)



# Missing Values fill karna — fillna()

# # A.Constant value se fill
# df["Marks"] = df["Marks"].fillna(0)
# print(df)


# B. Mean se fill
mean_marks = pd.to_numeric(
    df["Marks"], errors="coerce"
).mean()

df["Marks"] = pd.to_numeric(
    df["Marks"], errors="coerce"
).fillna(mean_marks)


# # C. Median se fill
# numeric_marks = pd.to_numeric(
#     df["Marks"], errors="coerce"
# )

# df["Marks"] = numeric_marks.fillna(
#     numeric_marks.median()
# )

# # D. Mode se fill
# df["Department"] = df["Department"].fillna(
#     df["Department"].mode()[0]
# )


# # E. Forward fill and Backward fill
# # ffill() previous available value se fill karta hai.
# df["Marks"] = df["Marks"].ffill()
# # bfill() next available value se fill karta hai.
# df["Marks"] = df["Marks"].bfill()


# df["Marks"] = df["Marks"].fillna(df["Marks"].mean())
# print(df)



# # Duplicate Records remove
# print(df.duplicated())
# # Count duplicates:
# print("Duplicate rows:", df.duplicated().sum())
# # Duplicate rows remove karna
# df = df.drop_duplicates()
# print(df)

# # C. keep parameter
# df.drop_duplicates(keep="first")
# df.drop_duplicates(keep="last")
# df.drop_duplicates(keep=False)

# # Specific column ke basis par duplicate
# df.drop_duplicates(subset=["Name"])


# # Incorrect Data Types fix
# marks = pd.Series(["85", "90", "78"])
# print(marks.dtype)
# # astype() method
# marks = marks.astype(int)
# print(marks.dtype)

# # pd.to_numeric()
# marks = pd.Series(["85", "90", "unknown", "78"])

# marks = pd.to_numeric(
#     marks,
#     errors="coerce"
# )

# print(marks)


# # Date conversion
# dates = pd.Series([
#     "2026-01-10",
#     "2026-02-15",
#     "invalid"
# ])

# dates = pd.to_datetime(
#     dates,
#     errors="coerce"
# )

# print(dates)



# # Inconsistent Text Cleaning

# # Extra spaces remove — strip()
# df["Name"] = df["Name"].str.strip()

# # Lowercase — lower()
# df["Department"] = (
#     df["Department"].str.strip().str.lower()
# )
# print(df)


# Title case — title()
df["Department"] = (
    df["Department"].str.strip().str.title()
)
print(df)

# uppercase
df["Department"] = (
    df["Department"].str.strip().str.upper()
)
print(df)

# Replace inconsistent values
df["Department"] = df["Department"].replace({
    "Computer Science": "CSE",
    "Electronics": "ECE"
})

df["Name"] = df["Name"].str.strip().str.title()