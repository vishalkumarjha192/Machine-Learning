import numpy as np

# Rows = Students
# Columns = Maths, Physics, Computer Science

marks = np.array([
    [80, 85, 90],
    [75, 80, 85],
    [90, 95, 88],
    [65, 70, 75]
])

print("STUDENT MARKS")
print(marks)

print("\nARRAY INFORMATION")
print("Shape:", marks.shape)
print("Dimensions:", marks.ndim)
print("Total Elements:", marks.size)
print("Data Type:", marks.dtype)

print("\nMARKS ANALYSIS")
print("Average Marks:", np.mean(marks))
print("Highest Marks:", np.max(marks))
print("Lowest Marks:", np.min(marks))

print("\nAVERAGE PER STUDENT")
print(np.mean(marks, axis=1))

print("\nAVERAGE PER SUBJECT")
print(np.mean(marks, axis=0))

print("\nTOTAL PER STUDENT")
print(np.sum(marks, axis=1))

print("\nSTANDARD DEVIATION PER SUBJECT")
print(np.std(marks, axis=0))