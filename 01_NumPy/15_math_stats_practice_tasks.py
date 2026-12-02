import numpy as np

"""Task 1. Create two arrays and perform addition, subtraction, multiplication and division.
"""

# array1 = np.array([10, 20, 30])
# array2 = np.array([2, 4, 6])
# print("Addition:", array1 + array2)
# print("Subtraction:", array1 - array2)
# print("Multiplication:", array1 * array2)
# print("Division:", array1 / array2)





""" Task 2. Calculate mean, median, maximum, minimum and sum of [12, 15, 18, 20, 25]."""

# arr = np.array([12, 15, 18, 20, 25])
# print(np.mean(arr))
# print(np.median(arr))
# print(np.min(arr))
# print(np.max(arr))
# print(np.size(arr))





""" Task 3. Using a 4 × 3 matrix, calculate row-wise and column-wise averages. """

# arr = np.arange(1,13)
# arr1=arr.reshape(4,3)
# print(arr1)
# print("row-wise average :", np.mean(arr1,axis=1))
# print("column-wise averages : ", np.mean(arr1,axis=0))



""" Task 4. Calculate variance and standard deviation for [10, 20, 30, 40, 50]. """

# arr = np.array([10, 20, 30, 40, 50])
# print(np.std(arr))
# print(np.var(arr))





""" Task 5. Calculate the dot product of [2, 4, 6] and [1, 3, 5]. """ 

# arr1 = np.array([2, 4, 6])
# arr2 = np.array([1, 3, 5])
# print("Dot Product: ", arr1.dot(arr2))



"""Task 6. Multiply a (2, 3) matrix by a (3, 2) matrix using @. """
# arr = np.random.randint(20,100, size=6)
# arr1 = arr.reshape(2,3)
# arr2 = arr.reshape(3,2)
# print("multiply using @ : ", arr1 @ arr2)



"""Task 7. Create a 3 × 3 identity matrix and verify A @ I = A."""

# A = np.array([
#     [2, 4],
#     [6, 8]
# ])
# I = np.eye(2,dtype=int)
# print(A@I)



"""Task 8. Calculate the determinant and inverse of [[4, 7], [2, 6]]."""

# arr = np.array(
#   [[4, 7],
#   [2, 6]]
# )
# print(np.linalg.inv(arr))



"""Task 9. Calculate MSE and RMSE for actual and predicted values."""

actual = np.array([100, 200, 300, 400])
predicted = np.array([90, 210, 280, 420])

error = actual - predicted
squ_error = error ** 2
# MSE
mse = np.mean(squ_error)

# RMSE
rmse = np.sqrt(mse)

print("MSE : ", mse)
print("RMSE : ", rmse)








"""calculate_statistics(data) — mean, median, min, max, standard deviation.



calculate_subject_average(data) — column-wise average.



calculate_student_average(data) — row-wise average.



calculate_mse(actual, predicted) — mean squared error.



calculate_rmse(actual, predicted) — root mean squared error.



matrix_analysis(A) — determinant and inverse where valid."""
