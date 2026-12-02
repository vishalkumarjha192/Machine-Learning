import numpy as np

# arr = np.zeros((5,5,5), dtype=int)
# print(arr)

# arr1 = np.ones((3,3), dtype=int)
# print(arr1)

# import numpy as np

# arr = np.array([
#     [10, 20, 30],
#     [40, 50, 60],
#     [70, 80, 90]
# ],dtype=float)

# print("Array:")
# print(arr)

# print("\nShape:", arr.shape)
# print("Dimensions:", arr.ndim)
# print("Total Elements:", arr.size)
# print("Data Type:", arr.dtype)


# import numpy as np

# arr = np.array([5, 10, 15, 20, 25, 30])

# print(arr.shape)
# print(arr.ndim)
# print(arr.size)


# arr = np.array([
#     [1, 2, 3, 4],
#     [5, 6, 7, 8],
#     [9, 10, 11, 12]
# ])

# print(arr.shape)
# print(arr.ndim)
# print(arr.size)


# arr = np.ones((2, 3, 4))

# print(arr.shape)
# print(arr.ndim)
# print(arr.size)
# print(arr.dtype)




import numpy as np

# Student marks in 3 subjects
marks = np.array([
    [80, 85, 90],
    [75, 80, 85],
    [90, 95, 88],
    [65, 70, 75]
])

# Display dataset
print("STUDENT MARKS")
print(marks)

# Array properties
print("\nARRAY INFORMATION")
print("Shape:", marks.shape)
print("Dimensions:", marks.ndim)
print("Total Elements:", marks.size)
print("Data Type:", marks.dtype)

# Numerical analysis
print("\nMARKS ANALYSIS")
print("Average Marks:", np.mean(marks))
print("Highest Marks:", np.max(marks))
print("Lowest Marks:", np.min(marks))

# Calculate average marks per student
print("\nAVERAGE PER STUDENT")
print(np.mean(marks, axis=1))
