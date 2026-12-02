
import numpy as np

# 1. Dataset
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

# 2. Total and average
total = np.sum(students, axis=1)
average = np.mean(students, axis=1)

# 3. Subject analysis
subject_avg = np.mean(students, axis=0)

# 4. Topper
topper = np.argmax(total)

# 5. Pass/fail
passed = np.all(students >= 40, axis=1)
result = np.where(passed, "Pass", "Fail")

# 6. Normalization
minimum = np.min(students, axis=0)
maximum = np.max(students, axis=0)
normalized = (students - minimum) / (maximum - minimum)

# 7. Ranking
ranking = np.argsort(total)[::-1]

# 8. Report
print("===== STUDENT PERFORMANCE REPORT =====")
print("Total Marks:", total)
print("Average Marks:", np.round(average, 2))
print("Subject Averages:", np.round(subject_avg, 2))
print("Topper: Student", topper + 1)
print("Topper Total:", total[topper])
print("Pass/Fail:", result)
print("Ranking:", ranking + 1)
print("Normalized Data:\n", np.round(normalized, 2))
