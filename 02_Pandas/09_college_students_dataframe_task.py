import pandas as pd

data = {
    'Student_ID': [101, 102, 103, 104, 105, 106, 107, 108, 109, 110],
    'Name': ['Aman', 'Priya', 'Rahul', 'Sneha', 'Rohit',
             'Anjali', 'Vikas', 'Neha', 'Arjun', 'Pooja'],
    'Age': [20, 21, 19, 22, 20, 21, 23, 19, 22, 20],
    'Course': ['BCA', 'BSc', 'BCA', 'MCA', 'BSc',
               'MCA', 'BCA', 'BSc', 'MCA', 'BCA'],
    'Python_Marks': [85, 92, 67, 78, 88, 95, 72, 81, 90, 76],
    'Maths_Marks': [78, 89, 72, 85, 69, 91, 80, 75, 88, 82],
    'ML_Marks': [90, 95, 65, 80, 84, 93, 70, 86, 92, 79]
}

df = pd.DataFrame(data)

# # print(df)
# print("First 5 rows:")
# print(df.head())

# print("\nLast 5 rows:")
# print(df.tail())

# print("\nDataFrame Information:")
# df.info()

# print("\nStatistical Description:")
# print(df.describe())

# Calculate Total Marks
df['Total'] = df['Python_Marks'] + df['Maths_Marks'] + df['ML_Marks']

# Calculate Average Marks
df['Average'] = df['Total'] / 3



# Filter students with Average above 75.
result = df[df['Average'] > 75]
print(result)


# Find the topper.
topper = df.loc[df['Average'].idxmax()]

print("Topper:")
print(topper)



# Add a Pass/Fail column.
df['Result'] = (
    (df['Python_Marks'] >= 40) &
    (df['Maths_Marks'] >= 40) &
    (df['ML_Marks'] >= 40)
)

df['Result'] = df['Result'].map({
    True: 'Pass',
    False: 'Fail'
})

print(df)




# Rename at least one column.
df.rename(
    columns={'Python_Marks': 'Python_Score'},
    inplace=True
)

print(df)



# Save the final DataFrame as college_students.csv
print(df.to_csv("09_output_college_students.csv", index=False))