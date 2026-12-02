import numpy as np

##  Exercise 1 – Create a 1D Array
# # Create a NumPy array containing numbers from 10 to 100 with a difference of 10.
# # Find its shape, dimensions and size.

# arr = np.random.randint(10,100,10)
# print("shape: ", arr.shape)
# print("dimensions : ", arr.ndim )
# print("size : ", arr.size )



"""Exercise 2 – Create a 2D Array

Create a 3 × 4 array using numbers from 1 to 12.

Find:
- Shape
- ndim
- Size
- dtype

"""
# arr = np.random.randint(1,12,(3,4))
# print("shape: ", arr.shape)
# print("dimensions: ", arr.ndim)
# print("size: ", arr.size)
# print("data type: ", arr.dtype)



# # Exercise 3 – Create a 3D Array
# #  Create a 3D Array using np.ones() function
# arr = np.ones((2,3,4))
# print(arr)



"""
Exercise 4 – Array Creation

Create the following arrays:
- Five zeros.
- A 3 × 3 matrix of ones.
- Numbers from 1 to 20.
- Six equally spaced numbers between 0 and 10.
- A 4 × 4 identity matrix.
"""
# arr = np.zeros(5)
# arr1 = np.ones((3, 3))
# np.random.seed(64)  
# arr2 = np.random.randint(1,20)
# arr3 = np.random.randint(0,10,6)
# arr4 =np.eye((4,4))

# print("1D array of zeros: ", arr)
# print("2D array of ones: ", arr1) 
# print("3D array of random integers: ", arr2)
# print("Array of random integers: ", arr3)
# print("Identity matrix: ", arr4)



"""
Exercise 5 – Data Type

Create an array [10, 20, 30, 40] using float32.

Print the array and its dtype.

"""
# arr = np.array([10,20,30,40],dtype=float)
# print(arr.dtype)


"""Exercise 6 – ML Application

Create a dataset of five students and three subjects using NumPy.

Calculate the total marks and average marks for each student."""

# arr= np.array(
#   [
#     [80, 85, 90,78,35],
#     [75, 80, 85,90,45],
#     [90, 95, 100,88,55]
#   ]
# )
# print("Shape of the array: ", arr.shape)
# print("Dimensions of the array: ", arr.ndim)
# print(arr.mean(axis=1))  # Mean of each row
# print(arr.sum(axis=1))   # Sum of each row



# How do you calculate the total number of elements in a 3D array?
arr=np.random.randint(1,100,(3,3,3))
print(arr.size)
print(arr)