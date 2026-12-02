import numpy as np

# reshape()
# import numpy as np
# arr = np.arange(1, 13)
# new_arr = arr.reshape(3, 4)
# print("Original:")
# print(arr)
# print("\nReshaped:")
# print(new_arr)
# print("\nShape:", new_arr.shape)


# arr = np.arange(1, 13)

# a = arr.reshape(3, -1)
# b = arr.reshape(-1, 2)

# print(a)
# print("Shape:", a.shape)

# print(b)
# print("Shape:", b.shape)



#  1D to 3D
# import numpy as np

# arr = np.arange(1, 25)

# result = arr.reshape(2, 3, 4)

# print(result)
# print("Shape:", result.shape)
# print("Dimensions:", result.ndim)




# Flatten vs Ravel
# #  flatten()

# arr = np.array([
#     [1, 2, 3],
#     [4, 5, 6]
# ])

# result = arr.flatten()

# print("Original:")
# print(arr)

# print("Flattened:")
# print(result)

# print("Shape:", result.shape)




# # ravel()
# arr = np.array([
#     [10, 20, 30],
#     [40, 50, 60]
# ])

# result = arr.ravel()

# print(result)


# arr1 = np.array([[1, 2], [3, 4]])
# arr2 = np.array([[1, 2], [3, 4]])

# flat = arr1.flatten()
# rav = arr2.ravel()

# flat[0] = 100
# rav[0] = 200

# print("Original 1:", arr1)
# print("Original 2:", arr2)




# Transpose
# arr = np.array([
#     [1, 2, 3],
#     [4, 5, 6]
# ])

# result = arr.transpose()

# print("Original:")
# print(arr)

# print("\nTranspose:")
# print(result)

# print("Original shape:", arr.shape)
# print("New shape:", result.shape)



# arr = np.arange(1, 25).reshape(2, 3, 4)
# result = arr.transpose(1, 0, 2)
# print("Original shape:", arr.shape)
# print("New shape:", result.shape)



# # Resize
# # resize()
# """np.resize(array, new_shape)
# array.resize(new_shape)"""


# # np.resize()
# import numpy as np
# arr = np.array([1, 2, 3, 4])
# result = np.resize(arr, (3, 3))
# print(result)

# arr = np.array([1, 2, 3, 4, 5, 6])
# print(np.resize(arr, (2, 2)))


# # ndarray.resize()
# import numpy as np
# arr = np.array([1, 2, 3, 4])
# arr.resize((2, 3))
# print(arr)



# Broadcasting


# arr = np.array([10, 20, 30])
# number = 5
# result = arr + number
# print(result)



# a = np.array([10, 20, 30, 40])
# print(a + 5)
# print(a * 2)
# print(a - 3)

# a = np.array([10, 20, 30])
# b = np.array([1, 2, 3])
# print(a + b)


# 2D Broadcasting
# A = np.array([
#     [10, 20, 30],
#     [40, 50, 60]
# ])
# B = np.array([1, 2, 3])
# result = A + B
# print(result)

# C = np.array([
#     [100],
#     [200]
# ])
# result1 = A + C
# print(result1)



# 3D Broadcasting

# A = np.ones((2, 3, 4), dtype=int)
# B = np.array([10, 20, 30, 40])
# result = A + B
# print("Shape:", result.shape)
# print(result)

# C = np.array([
#     [10, 20, 30, 40],
#     [50, 60, 70, 80],
#     [90, 100, 110, 120]
# ])
# result1 = A + C
# print("Shape:", result1.shape)
# print(result1)



# D = np.array([
#     [10],
#     [20],
#     [30]
# ])
# result2 = A + D
# print("Shape:", result2.shape)
# print(result2[0])



# Rows = students, columns = subjects
X = np.array([
    [80, 70, 90],
    [60, 50, 70],
    [90, 80, 100]
])
# Mean of each column
mean = np.mean(X, axis=0)
# Broadcasting subtracts each column's mean
centered = X - mean
print("Feature means:")
print(mean)
print("\nCentered data:")
print(centered)
print("\nNew means:")
print(np.mean(centered, axis=0))




# Small grayscale image: 2 rows × 3 columns
image = np.array([
    [50, 100, 150],
    [80, 120, 200]
])
brightness = 30
bright_image = image + brightness
print("Original image:")
print(image)
print("\nBrighter image:")
print(bright_image)