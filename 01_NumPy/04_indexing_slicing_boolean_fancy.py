import numpy as np

# arr = np.array([10, 20, 30, 40, 50])

# print(arr[0])
# print(arr[1])
# print(arr[2])
# print(arr[3])
# print(arr[4])





# marks = np.array([85, 90, 75, 95, 80])
# # Positive Indexing
# print("First Student:", marks[0])
# print("Second Student:", marks[1])
# print("Third Student:", marks[2])
# print("Last Student:", marks[4])
# # Negative Indexing
# print(marks[-1])
# print(marks[-2])
# print(marks[-3])




# #  1D Array Slicing
# arr = np.array([10, 20, 30, 40, 50, 60])

# print(arr[1:4])
# print(arr[:3])
# print(arr[2:])
# print(arr[:])
# print(arr[::2])
# print(arr[::-1])



# # 2D Array Indexing
# arr = np.array([
#     [10, 20, 30],
#     [40, 50, 60],
#     [70, 80, 90]
# ])

# print(arr[0, 0])
# print(arr[0, 1])
# print(arr[1, 2])
# print(arr[2, 1])

# # Selecting Rows and Columns
# print(arr[0])
# print(arr[0, :])
# print(arr[1, :])
# print(arr[2, :])
# print("\n")
# print(arr[:, 0])
# print(arr[:, 1])
# print(arr[:, 2])
# print("\n")

# # Selecting Multiple Rows and Columns
# # First two rows
# print(arr[0:2, :])
# print("\n")
# # First three columns
# print(arr[:, 0:3])
# print("\n")
# # First two rows and first two columns
# print(arr[0:2, 0:2])



# # 3D Array Indexing and Slicing

# arr = np.array([
#     [
#         [1, 2, 3],
#         [4, 5, 6]
#     ],
#     [
#         [7, 8, 9],
#         [10, 11, 12]
#     ]
# ])

# print("Shape:", arr.shape)

# print(arr[0, 0, 0])
# print(arr[0, 1, 2])
# print(arr[1, 0, 1])
# print(arr[1, 1, 2])
# # Selecting Rows and Columns in 3D
# # First layer
# print(arr[0, :, :])

# # First row from both layers
# print(arr[:, 0, :])

# # Second column from both layers
# print(arr[:, :, 1])



# # Boolean Indexing
# import numpy as np
# marks = np.array([45, 85, 90, 60, 95, 70])
# result = marks > 80
# print(result)
# print(marks[result])
# print(result.dtype)
# print(marks[result])

# arr = np.array([10, 20, 30, 40, 50])
# print(arr[arr > 25])
# print(arr[arr < 30])
# print(arr[arr != 30])


# marks = np.array([45, 60, 75, 85, 95, 100])
# result = marks[(marks >= 60) & (marks <= 90)]
# print(result)
# result = marks[(marks < 50) | (marks > 90)]
# print(result)

# arr = np.array([10, 20, 30, 40, 50])
# print(arr[~(arr > 30)])



# # Boolean Indexing in 2D Arrays
# import numpy as np

# marks = np.array([
#     [80, 75, 90],
#     [45, 50, 55],
#     [90, 95, 85],
#     [60, 65, 70]
# ])

# # Find individual marks above 80
# print(marks[marks > 80])

# #  Select complete rows based on a condition
# result = marks[marks[:, 0] >= 80]
# print(result)




# # 1D Fancy Indexing
# import numpy as np
# arr = np.array([10, 20, 30, 40, 50, 60])
# result = arr[[0, 2, 4]]
# print(result)


# arr = np.array([
#     [10, 20],
#     [30, 40],
#     [50, 60],
#     [70, 80]
# ])
# print(arr[[0, 2]])


# arr = np.array([
#     [10, 20, 30],
#     [40, 50, 60],
#     [70, 80, 90]
# ])
# print(arr[:, [0, 2]])



# # Selecting specific elements
# arr = np.array([
#     [10, 20, 30],
#     [40, 50, 60],
#     [70, 80, 90]
# ])

# rows = [0, 1, 2]
# cols = [2, 0, 1]
# print(arr[rows, cols])



# # Fancy Indexing in 3D
# arr = np.array([
#     [[1, 2], [3, 4]],
#     [[5, 6], [7, 8]],
#     [[9, 10], [11, 12]]
# ])
# print(arr[[0, 2]])
