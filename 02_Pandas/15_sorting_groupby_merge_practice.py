# Practice Exercises
import pandas as pd

# # Exercise 1 — Sorting
# data = {
#     "Name": ["Aman", "Priya", "Rahul", "Neha", "Karan"],
#     "Marks": [76, 92, 85, 88, 95]
# }
# df=pd.DataFrame(data)
# sortValue = df.sort_values(
#   by="Marks",
#   ascending=False
# )
# print(sortValue)
# print(sortValue.head(3))



# # # Exercise 2 — GroupBy
# data = {
#     "Department": ["CSE", "ECE", "CSE", "ECE", "ME"],
#     "Marks": [85, 76, 92, 88, 70]
# }

# df = pd.DataFrame(data)
# # department_report = df.groupby("Department")["Marks"].mean()
# # print(department_report)



# # Exercise 3 — Aggregation
# """Find each department's:
# - Average marks
# - Maximum marks
# - Minimum marks
# - Number of students"""

# department_report = df.groupby("Department").agg(
#   Average_marks = ("Marks", "mean"),
#   maximum_marks = ("Marks", "max"),
#   minimum_marks = ("Marks", "min"),
# )
# print(department_report)



# # Exercise 4 — Merging

# # Create students DataFrame
# students = pd.DataFrame({
#     "Student_ID": [101, 102, 103, 104, 105],
#     "Name": ["Aarav", "Priya", "Rahul", "Sneha", "Rohan"]
# })

# # Create marks DataFrame
# marks = pd.DataFrame({
#     "Student_ID": [101, 102, 103, 104, 105],
#     "Marks": [85, 78, 92, 67, 74]
# })
# # # Display both DataFrames
# # print("Students DataFrame:")
# # print(students)

# # print("\nMarks DataFrame:")
# # print(marks)

# """Q. Perform inner join and left join."""
# # result1 = pd.merge(
# #   students,
# #   marks,
# #   on="Student_ID",
# #   how="inner"
# # )
# # print(result1)

# result2 = pd.merge(
#   students,
#   marks,
#   on="Student_ID",
#   how="left"
# )
# print(result2)




"""Exercise 5 — Mini Challenge

Create a dataset with 15 students and calculate:
- Department-wise average marks.
- Top 5 students.
- Department-wise student count.
- Pass/fail distribution.
- Save the final report to CSV."""


data = {
    "Student_ID": [f"S{i:02d}" for i in range(1, 16)],
    "Name": [
        "Rahul", "Priya", "Amit", "Neha", "Rohit",
        "Anjali", "Karan", "Sneha", "Arjun", "Pooja",
        "Vikram", "Simran", "Aditya", "Riya", "Aman"
    ],
    "Age": [20, 21, 20, 22, 21, 20, 22, 21, 20, 22, 21, 20, 22, 21, 20],
    "Gender": [
        "Male", "Female", "Male", "Female", "Male",
        "Female", "Male", "Female", "Male", "Female",
        "Male", "Female", "Male", "Female", "Male"
    ],
    "Department": [
        "CSE", "Mechanical", "Electrical", "Civil", "CSE",
        "Mechanical", "Electrical", "Civil", "CSE", "Mechanical",
        "Electrical", "Civil", "CSE", "Mechanical", "Electrical"
    ],
    "Marks": [85, 72, 90, 65, 78, 88, 76, 92, 95, 69, 84, 73, 89, 81, 67],
    "Attendance": [92, 80, 95, 70, 85, 90, 82, 98, 96, 75, 88, 78, 93, 86, 72],
    "Study_Hours": [5, 3, 6, 2, 4, 5, 3, 7, 8, 2, 5, 3, 6, 4, 2],
    "Backlogs": [0, 1, 0, 2, 0, 0, 1, 0, 0, 2, 0, 1, 0, 0, 2],
    "Grade": ["A", "B", "A+", "C", "B", "A", "B", "A+", "A+", "C", "A", "B", "A", "B", "C"]
}
df = pd.DataFrame(data)
# print(df)

Department_average = df.groupby("Department").agg(
  Average_Marks = ("Marks","mean")
)

print(Department_average)
Department_average.to_csv("15_output_department_average.csv")

sortStudent = df.sort_values(
  by="Marks"
)
print(sortStudent.head(3))


dept_count = df["Department"].value_counts()
print(dept_count)


df["Result"] = df["Marks"].apply(
    lambda x: "Pass" if x >= 40 else "Fail"
)
result_count = df["Result"].value_counts()
print(result_count)


df.to_csv("15_output_student_final_report.csv", index=False)