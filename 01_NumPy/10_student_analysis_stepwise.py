import numpy as np

students = np.array([
    [85, 78, 90],
    [72, 65, 70],
    [90, 88, 95],
    [45, 50, 40],
    [60, 72, 68],
    [95, 92, 89],
    [35, 40, 38],
    [80, 85, 82]
])

print(students)
print("Shape:", students.shape)
print("Dimensions:", students.ndim)
print("Total values:", students.size)

total_marks = np.sum(students, axis=1)
average_marks = np.mean(students, axis=1, dtype=np.int32)

print("Total:", total_marks)
print("Average:", np.round(average_marks, 2))

subject_average = np.mean(students, axis=0)
subject_highest = np.max(students, axis=0)
subject_lowest = np.min(students, axis=0)

print("Average:", np.round(subject_average, 2))
print("Highest:", subject_highest)
print("Lowest:", subject_lowest)


topper_index = np.argmax(total_marks)
lowest_index = np.argmin(total_marks)

print("Topper: Student", topper_index + 1)
print("Topper Marks:", total_marks[topper_index])

print("Lowest: Student", lowest_index + 1)
print("Lowest Marks:", total_marks[lowest_index])


passing_marks = 40
passed = np.all(students >= passing_marks, axis=1)
print("Pass status:", passed)
result = np.where(passed, "Pass", "Fail")
print(result)


minimum = np.min(students, axis=0)
maximum = np.max(students, axis=0)
normalized = (students - minimum) / (maximum - minimum)
print(np.round(normalized, 2))