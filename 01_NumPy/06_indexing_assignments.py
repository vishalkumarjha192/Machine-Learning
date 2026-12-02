import numpy as np

# #  Assignment 1: Create a 1D array of 20 elements and print its first, last and middle elements.

# arr = np.arange(1, 21, dtype=int)  # Create a 1D array of 20 elements
# print("First element:", arr[0])
# print("Last element:", arr[-1])
# print("Middle element:", arr[len(arr)//2])


# # Assignment 2: Create a 2D array of shape (4,5) and extract the second row and fourth column.

# np.random.seed(64)  
# arr =np.random.randint(1,100, size=(4, 5))
# print("2D Array:\n", arr)
# result = arr[1,4]
# print("Second row, fourth column:", result)


# # Assignment 3: Create a 3D array of shape (3,2,4) and access the element at [2,1,3].

# np.random.seed(64)
# arr = np.random.randint(1, 100, size=(3,2,4))
# result = arr[2, 1, 3]
# print("3D Array:\n", arr)
# print("Element at [2,1,3]:", result)



# # Assignment 4: Given marks [35, 55, 75, 85, 95], select marks between 50 and 90.

# marks = np.array([35, 55, 75, 85, 95])
# result = marks[(marks >= 50) & (marks <= 90)]
# print("Marks between 50 and 90:", result)




# # Assignment 5: Create a 5×5 array and use Fancy indexing to select rows 0, 2 and 4.
# arr = np.random.randint(1, 100, size=(5, 5))
# print("2D Array:\n", arr)
# row = (0,2,4)
# print(arr[row, :])




#Assignment 6: Build a student dataset with at least 10 records and select students scoring above 75 in two subjects.

np.random.seed(64)
# Create a dataset with 10 students and 4 subjects (Maths, Physics, CS, Attendance)
data = np.random.randint(40, 100, size=(10, 4))
print("COMPLETE DATASET")
print(data)
result = data[(data[:, 0] > 75) & (data[:, 2] > 75)]
print("\nStudents scoring above 75 in Maths and CS:")
print(result)


