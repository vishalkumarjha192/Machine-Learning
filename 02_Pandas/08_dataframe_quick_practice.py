import pandas as pd
import numpy as np

data = {
  "Name" : ["Vishal", "sumit", "Aryan"],
  "age " : [20, 21, 19],
  "marks" : [65, 57, 89]
}

df = pd.DataFrame(data)
print(df["marks"])
print(df.iloc[0:2])

result = df[df["marks"] > 75]
print(result)

print(df.rename(columns={"marks" : "score"}))
print(df.to_csv("08_output_students.csv", index=False))