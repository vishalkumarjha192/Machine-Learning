import numpy as np

# # Question: Create numbers from 1 to 20 and convert them into a 4 × 5 matrix.

# arr = np.arange(1, 21)
# matrix = arr.reshape(4, 5)
# print(matrix)
# print(matrix.shape)
# print(matrix.size)



#  Create a 2 × 3 matrix, flatten it and transpose it.

# arr = np.array([
#     [10, 20, 30],
#     [40, 50, 60]
# ])

# print("Flattern:")
# print(arr.flatten())
# # print(arr.ravel())

# print("Transport")
# print(arr.transpose())




"""Question: Three students have marks in three subjects. Add bonus marks [5, 10, 15] to the corresponding subjects."""
# marks = np.array([
#     [70, 80, 90],
#     [60, 75, 85],
#     [90, 85, 80]
# ])

# bonus = np.array([5, 10, 15])

# print(marks + bonus)




"""Question: Subtract each column's mean from the dataset."""
data = np.array([
    [10, 20],
    [20, 30],
    [30, 40]
])

column_mean = data.mean(axis=0)
normalized = data - column_mean
print(normalized)