"""Build a College Performance Analytics Dashboard Dataset using Pandas.

Your dataset should contain at least 20 students with:
- Student_ID
- Name
- Department
- Age
- Marks
- Attendance
Tasks:
1. Sort students by marks.
2. Find top 5 students.
3. Calculate department-wise average marks.
4. Calculate maximum and minimum marks.
5. Count students in each department.
6. Find department-wise attendance average.
7. Create pass/fail distribution using crosstab().
8. Create another DataFrame containing student fees and merge it using Student_ID.
9. Export the final dataset to CSV."""



import pandas as pd

data = [
    ["S001", "Aarav", "CSE", 20, 85, 92],
    ["S002", "Diya", "Mechanical", 21, 72, 85],
    ["S003", "Arjun", "Electrical", 20, 90, 96],
    ["S004", "Ananya", "Civil", 22, 65, 78],
    ["S005", "Vivaan", "CSE", 19, 78, 88],
    ["S006", "Ishita", "Mechanical", 21, 88, 94],
    ["S007", "Reyansh", "Electrical", 20, 76, 82],
    ["S008", "Saanvi", "Civil", 21, 92, 98],
    ["S009", "Aditya", "CSE", 22, 95, 97],
    ["S010", "Kiara", "Mechanical", 20, 69, 80],
    ["S011", "Krishna", "Electrical", 21, 84, 91],
    ["S012", "Myra", "Civil", 19, 73, 86],
    ["S013", "Kabir", "CSE", 20, 89, 93],
    ["S014", "Pari", "Mechanical", 22, 81, 89],
    ["S015", "Ishaan", "Electrical", 19, 67, 75],
    ["S016", "Aadhya", "CSE", 21, 91, 96],
    ["S017", "Dhruv", "Civil", 20, 77, 84],
    ["S018", "Riya", "Mechanical", 19, 86, 95],
    ["S019", "Atharv", "Electrical", 22, 79, 87],
    ["S020", "Navya", "CSE", 20, 83, 90],
    ["S021", "Yash", "Civil", 21, 88, 93],
    ["S022", "Meera", "Mechanical", 20, 74, 81],
    ["S023", "Rudra", "Electrical", 21, 93, 97],
    ["S024", "Tara", "CSE", 19, 68, 79],
    ["S025", "Om", "Civil", 22, 82, 89]
]

columns = [
    "Student_ID", "Name", "Department",
    "Age", "Marks", "Attendance"
]

df = pd.DataFrame(data, columns=columns)

# # Display DataFrame
# print(df)

# # Save dataset as CSV
# df.to_csv("16_output_college_performance_dataset.csv", index=False)


sortedByMarks = df.sort_values(
  by="Marks",
  ascending=False
)
print(sortedByMarks.head(5))


dept_avg = df.groupby(
  "Department"
).agg(
  Average_marks = ("Marks", "mean")
)
print(dept_avg)


mark = df.groupby("Department").agg(
    Maximum_marks=("Marks", "max"),
    minimum_marks=("Marks", "min")
)

print(mark)

dept_count = df.groupby("Department").value_counts()
print(dept_count)


dpt_avg = df.groupby(
  "Department"
).agg(
  Average_attendance = ("Attendance", "mean")
)
print(dpt_avg)


df["Result"] = df["Marks"].apply(
  lambda marks : "Pass" if marks >= 45 else "Fail"
)
# print(df[["Name", "Marks", "Result"]])

distribution = pd.crosstab(
    df["Department"],
    df["Result"],
    margins=True
)

print(distribution)


fees_data = {
    "Student_ID": [
        "S001", "S002", "S003", "S004", "S005",
        "S006", "S007", "S008", "S009", "S010",
        "S011", "S012", "S013", "S014", "S015",
        "S016", "S017", "S018", "S019", "S020",
        "S021", "S022", "S023", "S024", "S025"
    ],
    "Fees": [
        50000, 45000, 48000, 40000, 50000,
        45000, 48000, 40000, 50000, 45000,
        48000, 40000, 50000, 45000, 48000,
        50000, 40000, 45000, 48000, 50000,
        40000, 45000, 48000, 50000, 40000
    ]
}
fees_df = pd.DataFrame(fees_data)

final_df = pd.merge(
    df,
    fees_df,
    on="Student_ID",
    how="inner"
)

print(final_df)

final_df.to_csv("./16_output_final_dataset_with_fees.csv")