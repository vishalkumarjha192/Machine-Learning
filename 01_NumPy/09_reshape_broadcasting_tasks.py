import numpy as np

"""Task 1: Create an array from 1 to 24 and reshape it into (2, 3, 4)."""
# arr = np.arange(1, 25)
# arr1= arr.reshape(2, 3, 4)
# print(arr1)



"""Task 2: Convert a 3 × 3 matrix into a 1D array using flatten() and ravel()."""
# arr = np.arange(1, 10)
# arr1 = arr.reshape(3, 3)
# print(arr1.flatten())
# print(arr1.ravel())



"""Task 3: Transpose a matrix with shape (4, 2)."""
# arr = np.arange(1,9)
# arr1 = arr.reshape(4, 2)
# print(arr1.T)



"""Task 4: Use np.resize() to resize [10, 20, 30] into (2, 3)."""
# arr = np.array(
#     [10, 20, 30]
# )
# print(np.resize(arr, (2,3)))



"""Task 5: Add [10, 20, 30] to every row of a (4, 3) matrix using broadcasting."""
# arr = np.arange(1,13)
# arr1 = arr.reshape(4, 3)
# a1 = [10, 20, 30]
# print(arr1 + a1)



"""Task 6: Create a (2, 3, 4) array and add a (3, 1) array using broadcasting."""
arr = np.arange(1,25)
a=np.arange(1,4)
a1 = a.reshape(3, 1)
arr1 = arr.reshape(2, 3, 4)
print(arr1 + a1)