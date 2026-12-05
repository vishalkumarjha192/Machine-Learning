import pandas as pd
import numpy as np

# # Q1. Create a Series containing 10, 20, 30, 40.
# a = pd.Series(
#   [10, 20, 30, 40]
# )
# print(a)



# #  Q2. Create a Series with labels A, B, C and values 50, 60, 70.

b = pd.Series(
  [50, 60, 70],
  index=["A", "B", "C"]
)
# print(b)



# # Q3. Find the average of a Series named marks.
# print(b.mean())



# Q4. Select the third element using position.
print(b.iloc[2])


# Q5. Count missing values in a Series.
print(b.min())
