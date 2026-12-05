# Setup — Create a Student Dataset
import pandas as pd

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
    "Age": [20, 19, 21, 20, 22, 19, 21, 20],
    "Marks": [85, 92, 76, 88, 95, 70, 82, 90]
}
df = pd.DataFrame(data)

# Sorting — To arrange the data in order

# # A. sort_values()
# result1 = df.sort_values(by="Marks")
# print(result1[["Name", "Marks"]])

# age = df.sort_values(by="Age")
# print(result[["Name", "Age"]])



# # B. Descending order
# result = df.sort_values(
#   by="Marks",                        ascending=False
# )

# print(result[["Name","Marks"]])


# # C. Multiple-column sorting
# result = df.sort_values(
#   by = ["Department", "Marks"],
#   ascending=[True, False]
# )
# print(result[["Name", "Department", "Marks"]])



# # D. sort_index()
# result = df.sort_index(ascending=False)
# print(result)
# # Ye rows ko index ke descending order mein arrange karega



# GroupBy — Data divide into groups 
# groupby()


# A. Basic GroupBy

# groups = df.groupby("Department")
# print(groups["Marks"].mean())


# B. GroupBy with multiple statistics
# print(
#     df.groupby("Department")["Marks"].sum()
# )
# print(
#     df.groupby("Department")["Marks"].max()
# )
# print(
#     df.groupby("Department")["Marks"].min()
# )

# C. GroupBy multiple columns
# result = df.groupby(
#     ["Department", "Age"]
# )["Marks"].mean()
# print(result)



# Aggregation — agg()

# # A. Single aggregation
# result = df.groupby("Department").agg({
#     "Marks": "mean"
# })
# print(result)


# # B. Multiple aggregations on one column
# result = df.groupby("Department").agg({
#     "Marks": ["mean", "min", "max", "count"]
# })
# print(result)


# # C. Different aggregations on different columns
# result = df.groupby("Department").agg({
#     "Marks": ["mean", "max"],
#     "Age": ["mean", "min"],
#     "Student_ID": "count"
# })
# print(result)



# # D. Custom column names using Named Aggregation
# result = df.groupby("Department").agg(
#     Average_Marks=("Marks", "mean"),
#     Highest_Marks=("Marks", "max"),
#     Lowest_Marks=("Marks", "min"),
#     Total_Students=("Student_ID", "count")
# )
# print(result)


# # value_counts() — Frequency Count
# print(df["Department"].value_counts())



# # A. Percentage distribution
# print(
#     df["Department"].value_counts(normalize=True) * 100
# )

# # B. Include missing values
# print(
#   df["Department"].value_counts(dropna=False)
# )


# # C. Sorting frequency
# print(
#     df["Department"].value_counts().sort_index()
# )



# Merging — combine two DataFrame

# A. Create two datasets
students = pd.DataFrame({
    "Student_ID": [101, 102, 103, 104],
    "Name": ["Rahul", "Priya", "Aman", "Neha"]
})

marks = pd.DataFrame({
    "Student_ID": [101, 102, 103, 105],
    "Marks": [85, 92, 76, 88]
})

# print("Students:")
# print(students)

# print("\nMarks:")
# print(marks)

# # B. Inner Join — how="inner"
# result = pd.merge(
#     students,
#     marks,
#     on="Student_ID",
#     how="inner"
# )
# print(result)


# # C. Left Join — how="left"
# result = pd.merge(
#     students,
#     marks,
#     on="Student_ID",
#     how="left"
# )

# print(result)

# # D. Right Join — how="right"
# result = pd.merge(
#     students,
#     marks,
#     on="Student_ID",
#     how="right"
# )

# print(result)


# # E. Outer Join — how="outer"
# result = pd.merge(
#     students,
#     marks,
#     on="Student_ID",
#     how="outer"
# )

# print(result)


# # F. Different column names ke basis par merge
# result = pd.merge(
#     students,
#     marks.rename(columns={"Student_ID": "ID"}),
#     left_on="Student_ID",
#     right_on="ID",
#     how="inner"
# )
# print(result)




# Concatenation — concat()

batch_a = pd.DataFrame({
    "Name": ["Rahul", "Priya"],
    "Marks": [85, 92]
})

batch_b = pd.DataFrame({
    "Name": ["Aman", "Neha"],
    "Marks": [76, 88]
})

# # # A. Row-wise concatenation
# # result = pd.concat(
# #     [batch_a, batch_b],
# #     ignore_index=True
# # )

# print(result)



# # B. Column-wise concatenation
# names = pd.DataFrame({
#     "Name": ["Rahul", "Priya", "Aman"]
# })

# scores = pd.DataFrame({
#     "Marks": [85, 92, 76]
# })

# result = pd.concat(
#     [names, scores],
#     axis=1
# )

# print(result)


# join() — Index ke basis par combining
student_names = pd.DataFrame({
    "Name": ["Rahul", "Priya", "Aman"]
}, index=[101, 102, 103])

student_marks = pd.DataFrame({
    "Marks": [85, 92, 76]
}, index=[101, 102, 103])

result = student_names.join(student_marks)

print(result)