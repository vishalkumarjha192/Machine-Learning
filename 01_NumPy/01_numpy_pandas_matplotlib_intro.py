import numpy as np
import matplotlib.pyplot as plt
import pandas as pd
from pandas import DataFrame
import seaborn as sns

arr=np.array([10, 20, 30, 40, 50])
print(np.sum(arr))
print(np.mean(arr))
print(np.max(arr))
print(np.min(arr))
print(np.shape(arr))
print(np.size(arr))


df1=pd.DataFrame({
  "Name" : ["Vishal", "sumit", "Aryan"],
  "Age" : [20, 21, 19],
  "Marks" : [90, 56, 70]
})

print(df1[df1["Marks"] > 70])


# Products = ["A", "B", "C", "D"]
# Sales = [100, 150, 80, 200]

# plt.bar(Products, Sales)
# plt.title("Sales of Products")
# plt.xlabel("Products")
# plt.ylabel("Sales")
# plt.show()  


# Hours = [1, 2, 3, 4, 5]
# Marks = [20, 35, 50, 70, 90]

# sns.heatmap(
#   df1[["Hours", "Marks"]].corr(),
#   annot=True,
#   cmap="coolwarm",
#   )
# plt.show()