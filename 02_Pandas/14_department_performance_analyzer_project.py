"""Complete Mini Project — Department-wise Student Performance Analyzer"""


import pandas as pd

# Step 1: Create student dataset
data = {
    "Student_ID": [101, 102, 103, 104, 105, 106, 107, 108],
    "Name": [
        "Rahul", "Priya", "Aman", "Neha",
        "Karan", "Simran", "Rohit", "Anjali"
    ],
    "Department": [
        "CSE", "CSE", "ECE", "ECE",
        "CSE", "ME", "ME", "CSE"
    ],
    "Marks": [85, 92, 76, 88, 95, 70, 82, 90]
}

df = pd.DataFrame(data)

# Step 2: Sort students by marks
top_students = df.sort_values(
    by="Marks",
    ascending=False
)

print("TOP 3 STUDENTS")
print(top_students[["Name", "Department", "Marks"]].head(3))

# Step 3: Department-wise aggregation
department_report = df.groupby("Department").agg(
    Average_Marks=("Marks", "mean"),
    Highest_Marks=("Marks", "max"),
    Lowest_Marks=("Marks", "min"),
    Total_Students=("Student_ID", "count")
)

print("\nDEPARTMENT REPORT")
print(department_report)

# Step 4: Add pass/fail result
df["Result"] = df["Marks"].apply(
    lambda marks: "Pass" if marks >= 40 else "Fail"
)

print("\nSTUDENT RESULTS")
print(df[["Name", "Marks", "Result"]])

# Step 5: Department-wise result count
result_report = pd.crosstab(
    df["Department"],
    df["Result"]
)

print("\nPASS/FAIL REPORT")
print(result_report)

# Step 6: Department frequency
print("\nDEPARTMENT DISTRIBUTION")
print(df["Department"].value_counts())

# Step 7: Save reports
df.to_csv("14_output_student_analysis.csv", index=False)

department_report.to_csv(
    "14_output_department_report.csv"
)

print("\nFiles saved successfully!")
