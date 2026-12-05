import pandas as pd
import numpy as np
# # print(pd.__version__)

# marks = [85, 92, 76, 88]
# s = pd.Series(marks)
# print(s)


# s = pd.Series(
#     marks,
#     index=["Rahul", "Priya", "Aman", "Neha"]
# )
# print(s)


# student_marks = {
#     "Rahul": 85,
#     "Priya": 92,
#     "Aman": 76,
#     "Neha": 88
# }
# s = pd.Series(student_marks)
# # print(s)

# # Series properties
# print("Values:", s.values)
# print("Index:", s.index)
# print("Data Type:", s.dtype)
# print("Shape:", s.shape)
# print("Size:", s.size)
# print("Dimensions:", s.ndim)


# # loc — Label based
# print(s.loc["Priya"])
# print(s.loc["Aman"])

# # iloc — Position based
# print(s.iloc[0])
# print(s.iloc[2])


# # Slicing a Series
# print(s.iloc[0:3])


# # Mathematical operations on Series
# marks = pd.Series([85, 92, 76, 88])
# print("Addition:", marks + 5)
# print("Subtraction:", marks - 5)
# print("Multiplication:", marks * 2)
# print("Division:", marks / 2)


# # Statistical operations

# marks = pd.Series([85, 92, 76, 88, 95])

# print("Sum:", marks.sum())
# print("Mean:", marks.mean())
# print("Median:", marks.median())
# print("Maximum:", marks.max())
# print("Minimum:", marks.min())
# print("Standard Deviation:", round(marks.std(), 2))




# # Conditional filtering
# marks = pd.Series(
#     [85, 92, 76, 88, 65],
#     index=["Rahul", "Priya", "Aman", "Neha", "Rohit"]
# )

# high_marks = marks[marks > 80]
# print(high_marks)




#  Handling missing values in Series
marks = pd.Series([85, 92, None, 88, None])
# print(marks)

# Check missing values:
print(marks.isnull())
print("Missing values:", marks.isnull().sum())

# Remove Missing values:
clean_marks = marks.dropna()
print(clean_marks)

# fill messing value
filled_marks = marks.fillna(marks.mean())
print(filled_marks)