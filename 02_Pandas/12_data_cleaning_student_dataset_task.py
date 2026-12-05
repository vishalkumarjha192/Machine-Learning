import pandas as pd
import numpy as np
"""Create a dataset containing at least 10 students with these columns:
- Student_Name
- Age
- Marks
- Department
- Attendance"""

data = {
    "Student_Name": [
        " Aarav Sharma ", "Priya Verma", "Rahul Singh",
        "Sneha Gupta", " Rohan Kumar ", "Ananya Das",
        "Karan Patel", "Neha Joshi", "Vikram Rao",
        "Pooja Mehta", "Aditya Mishra", "Isha Kapoor",
        "Arjun Nair", "Simran Kaur", "Mohit Yadav"
    ],
    "Age": [20, 21, 19, 20, 22, 19, 21, 20, 22, 19, 21, 20, 22, 19, 21],
    "Marks": [85, 78, 92, np.nan, 74, 89, 56, 81, 63,
              95, 72, "Absent", 69, 76, 83],
    "Department": [
        "Computer Science", "Information Technology",
        "Computer Science", "Electronics", "Mechanical",
        "Information Technology", "Civil", "Electronics",
        "Mechanical", "Computer Science", "Civil",
        "Information Technology", "Electronics",
        "Computer Science", "Mechanical"
    ],
    "Attendance": [92, 88, 95, 80, 85, 94, 72, np.nan,
                   76, 98, 84, 91, 79, 87, 89]
}


df = pd.DataFrame(data)

# Display dataset
# print(df)
# Insert at least 2 missing values.
# Insert at least 1 duplicate row.
# Add extra spaces to some names.
# Make one numeric column contain a text value.


# Detect all missing values.
print(df.isnull().sum())
# df.dropna()
# print(df)


# 3. Convert numeric columns to numeric data types
# Invalid text such as 'Absent' becomes NaN
numeric_columns = ["Age", "Marks", "Attendance"]

for col in numeric_columns:
    df[col] = pd.to_numeric(df[col], errors="coerce")

# 4. Fill missing numeric values using median
for col in numeric_columns:
    df[col] = df[col].fillna(df[col].median())


# Fill missing numeric values using median.
df["Attendance"] = df["Attendance"].fillna(df["Attendance"].median())


# Remove duplicates.
df=df.drop_duplicates()



# Clean names and departments.
df["Student_Name"] = df["Student_Name"].str.strip()
df["Department"] = df["Department"].str.strip()


# Convert incorrect data types.
df["Age"] = df["Age"].astype(int)
df["Marks"] = df["Marks"].astype(float)
df["Attendance"] = df["Attendance"].astype(float)




# Save the cleaned dataset as final_students.csv.
df.to_csv("12_output_final_students.csv", index=False)