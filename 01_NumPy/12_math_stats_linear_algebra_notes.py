import numpy as np

# a = np.array([10, 20, 30])
# b = np.array([2, 4, 5])

# print("Addition:", a + b)
# print("Subtraction:", a - b)
# print("Multiplication:", a * b)
# print("Division:", a / b)
# print("Power:", a ** 2)
# print("Remainder:", a % b)


# arr = np.array([1, 4, 9, 16])

# print("Square root:", np.sqrt(arr))
# print("Square:", np.square(arr))
# print("Absolute:", np.abs([-5, -2, 3]))
# print("Rounded:", np.round([2.345, 4.678], 2))



# marks = np.array([80, 85, 90, 75, 70])

# print("Total:", np.sum(marks))
# print("Average:", np.mean(marks))
# print("Highest:", np.max(marks))
# print("Lowest:", np.min(marks))
# print("Median:", np.median(marks))
# print("Highest index:", np.argmax(marks))
# print("Lowest index:", np.argmin(marks))




# marks = np.array([
#     [80, 85, 90],
#     [75, 80, 85],
#     [90, 95, 88],
#     [65, 70, 75]
# ])
# print(np.mean(marks, axis=0))
# print(np.mean(marks, axis=1))
# print("Column totals:", np.sum(marks, axis=0))
# print("Row totals:", np.sum(marks, axis=1))


# a = np.array([48, 50, 52])
# b = np.array([20, 50, 80])

# print("Mean A:", np.mean(a))
# print("Variance A:", np.var(a))

# print("Mean B:", np.mean(b))
# print("Variance B:", np.var(b))



# data = np.array([10, 20, 30, 40, 50])

# print("Mean:", np.mean(data))
# print("Variance:", np.var(data))
# print("Standard deviation:", np.std(data))



# A = np.array([2, 3, 4])
# B = np.array([5, 6, 7])

# result = np.dot(A, B)

# print("Dot product:", result)



# A = np.array([2, 3, 4])
# B = np.array([5, 6, 7])

# print("Element-wise:", A * B)
# print("Dot product:", np.dot(A, B))





# A = np.array([
#     [1, 2],
#     [3, 4]
# ])

# B = np.array([
#     [5, 6],
#     [7, 8]
# ])
# result = A @ B
# print(result)



# Determinant and Inverse
# Determinant (np.linalg.det())
# A = np.array([
#     [2, 3],
#     [1, 4]
# ])

# det = np.linalg.det(A)

# print("Determinant:", det)



# Matrix inverse (np.linalg.inv())

# A = np.array([
#     [2, 3],
#     [1, 4]
# ])

# inverse = np.linalg.inv(A)

# print("Inverse:")
# print(inverse)

# print("\nCheck:")
# print(A @ inverse)



A = np.array([
    [1, 2],
    [2, 4]
])

print("Determinant:", np.linalg.det(A))