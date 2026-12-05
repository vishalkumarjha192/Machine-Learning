
import pandas as pd

# Step 1: Create student marks Series
marks = pd.Series(
    [85, 92, 36, 78, 65],
    index=["Rahul", "Priya", "Aman", "Neha", "Rohit"]
)

# Step 2: Display data
print("STUDENT MARKS")
print(marks)

# Step 3: Calculate statistics
print("\nAverage:", marks.mean())
print("Highest:", marks.max())
print("Lowest:", marks.min())

# Step 4: Filter high scorers
print("\nStudents scoring above 80:")
print(marks[marks > 80])

# Step 5: Generate pass/fail results
result = pd.Series(
    ["Pass" if mark >= 40 else "Fail" for mark in marks],
    index=marks.index
)

print("\nFinal Results:")
print(result)

# Step 6: Count pass and fail
print("\nPass count:", (result == "Pass").sum())
print("Fail count:", (result == "Fail").sum())
