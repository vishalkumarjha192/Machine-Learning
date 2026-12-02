
import numpy as np

# Student dataset
# Columns: Maths, Physics, CS, Attendance

data = np.array([
    [85, 78, 90, 90],
    [92, 88, 95, 95],
    [55, 60, 65, 65],
    [75, 80, 85, 80],
    [40, 45, 50, 55],
    [88, 92, 96, 98]
])

print("COMPLETE DATASET")
print(data)

# 1. Select first student
print("\nFirst Student:")
print(data[0])

# 2. Select last student
print("\nLast Student:")
print(data[-1])

# 3. Select all Maths marks
print("\nMaths Marks:")
print(data[:, 0])

# 4. Select all CS marks
print("\nComputer Science Marks:")
print(data[:, 2])

# 5. Select first three students
print("\nFirst Three Students:")
print(data[:3, :])

# 6. Select students scoring above 80 in Maths
print("\nMaths Marks Above 80:")
print(data[data[:, 0] > 80])

# 7. Select students with attendance above 75
print("\nAttendance Above 75:")
print(data[data[:, 3] > 75])

# 8. Select students scoring above 80 in Maths
# AND above 80 in CS
condition = (data[:, 0] > 80) & (data[:, 2] > 80)

print("\nHigh Performing Students:")
print(data[condition])

# 9. Fancy indexing: Select students 1, 3 and 5
print("\nSelected Students:")
print(data[[0, 2, 4]])

# 10. Average marks of each student
print("\nAverage Marks:")
print(np.mean(data[:, :3], axis=1))
