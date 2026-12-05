# Creating a DataFrame
import pandas as pd
import numpy as np


# # DataFrame from Dictionary
# data = {
#     "Name": ["Rahul", "Priya", "Aman", "Neha"],
#     "Age": [20, 21, 19, 20],
#     "Marks": [85, 92, 76, 88]
# }

# df = pd.DataFrame(data)
# print(df)

# # DataFrame from List of Dictionaries
# data = [
#     {"Name": "Rahul", "Marks": 85},
#     {"Name": "Priya", "Marks": 92},
#     {"Name": "Aman", "Marks": 76}
# ]

# df = pd.DataFrame(data)

# print(df)


# # DataFrame from NumPy Array

# marks = np.array([
#     [80, 85, 90],
#     [75, 80, 85],
#     [90, 95, 88],
#     [65, 70, 75]
# ])

# df = pd.DataFrame(
#     marks,
#     columns=["Python", "Maths", "Statistics"]
# )

# print(df)



# # DataFrame properties
# data = {
#     "Name": ["Rahul", "Priya", "Aman", "Neha"],
#     "Age": [20, 21, 19, 20],
#     "Marks": [85, 92, 76, 88]
# }

# df = pd.DataFrame(data)

# # print("Shape:", df.shape)
# # print("Size:", df.size)
# # print("Dimensions:", df.ndim)
# # print("Columns:", df.columns)
# # print("Index:", df.index)
# # print("Data Types:\n", df.dtypes)

# # # Inspecting a dataset
# # # head() — First rows
# # print(df.head())
# # print(df.head(2))
# # # tail() — Last rows
# # print(df.tail(2))
# # #  info() — Dataset information
# # df.info()
# # # describe() — Statistical summary
# # print(df.describe())

# # """Important distinction
# # - head() → Data ki starting rows
# # - tail() → Data ki ending rows
# # - info() → Structure and data types
# # - describe() → Statistical summary"""


# # # Select one column
# # print(df["Name"])
# # # Select multiple columns
# # print(df[["Name", "Marks"]])


# # # Selecting rows using loc and iloc
# # # loc — Label-based selection
# # print(df.loc[0])

# # # Specific row and column:
# # print(df.loc[0, "Name"])
# # print(df.loc[1, "Marks"])

# # # iloc — Position-based selection
# # print(df.iloc[0])
# # print(df.iloc[1, 2])

# # #  Select rows using slicing
# # print(df.iloc[0:3])

# # # Select particular rows and columns
# # print(df.loc[0:2, ["Name", "Marks"]])


# # Filtering DataFrame
# data = {
#     "Name": ["Rahul", "Priya", "Aman", "Neha", "Rohit"],
#     "Age": [20, 21, 19, 20, 22],
#     "Marks": [85, 92, 76, 88, 65]
# }
# df = pd.DataFrame(data)
# high_scorers = df[df["Marks"] > 80]
# print(high_scorers)

# # Multiple conditions — AND
# result = df[
#     (df["Marks"] > 80) & (df["Age"] >= 20)
# ]
# print(result)

# # Multiple conditions — OR
# result = df[
#     (df["Marks"] > 90) | (df["Age"] == 19)
# ]
# print(result)

# #  Adding new columns
# df["Result"] = [
#     "Pass" if marks >= 40 else "Fail"
#     for marks in df["Marks"]
# ]
# print(df)

# # Add a calculated column
# df["Percentage"] = (df["Marks"] / 100) * 100
# print(df[["Name", "Marks", "Percentage"]])

# # Add a constant column
# df["Department"] = "CSE"
# print(df[["Name", "Department"]])


# #  Deleting columns and rows
# df = df.drop(columns=["Department"])
# print(df.columns)


# # Delete a row
# df = df.drop(index=0)
# print(df)

# # Delete multiple columns
# df = df.drop(columns=["Age", "Percentage"])

# # Renaming columns
# df = df.rename(
#     columns={
#         "Name": "Student_Name",
#         "Marks": "Total_Marks"
#     }
# )
# print(df.columns)


# Reading CSV files
df = pd.read_csv("06_input_students_raw.csv",
                 usecols = ["Course","Age"])
# print(df.use)
print(df.head(5))
print(df.to_csv("06_output_course_age.csv", index=False))
print(df.tail(5))