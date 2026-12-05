"""Create a Student Marks Series Analyzer.
- Create a Series for at least 10 students.
- Use student names as index labels.
- Calculate mean, median, maximum and minimum.
- Find students scoring above 75.
- Identify missing values.
- Fill missing values using the mean.
- Generate pass/fail results using 40 as the passing threshold."""

import numpy as np
import pandas as pd

np.random.seed(64)
arr = np.random.randint(20,100,10)
s=pd.Series(arr,
            index=["vishal","aryan","sumit","ansh","lakshay","aditya","uttam","avinash","lucky","nirmal"])
# print(s)
# print("Averange : ",s.mean())
# print("median : ", s.median())
# print("Max :", s.max())
# print("Min :", s.min())

# result = s[s >= 75]
# print(result)

# print(s[s.isnull()])
# print(s.fillna(s.mean()))


result = pd.Series(
  ["Pass" if mark >= 40 else "Fail" for mark in s],
  index = s.index
)
print(result)

