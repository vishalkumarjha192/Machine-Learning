
import pandas as pd

# 1. Create dataset
data = {
    "Name": ["Rahul", "Priya", "Aman", "Neha", "Rohit"],
    "Age": [20, 21, 19, 20, 22],
    "Python": [85, 92, 76, 88, 65],
    "Maths": [78, 88, 65, 90, 72],
    "Statistics": [90, 95, 70, 86, 68]
}

df = pd.DataFrame(data)

# 2. Calculate total marks
subjects = ["Python", "Maths", "Statistics"]

df["Total"] = df[subjects].sum(axis=1)

# 3. Calculate average
df["Average"] = df[subjects].mean(axis=1)

# 4. Generate result
df["Result"] = df["Average"].apply(
    lambda x: "Pass" if x >= 40 else "Fail"
)

# 5. Find topper
topper_index = df["Total"].idxmax()
topper = df.loc[topper_index, "Name"]

# 6. Filter high performers
high_performers = df[df["Average"] > 80]

# 7. Display report
print("===== STUDENT PERFORMANCE REPORT =====")
print(df.round(2))

print("\nClass Average:", round(df["Average"].mean(), 2))
print("Topper:", topper)

print("\nHigh Performers:")
print(high_performers[["Name", "Average"]])

print("\nStatistical Summary:")
print(df[subjects].describe())
