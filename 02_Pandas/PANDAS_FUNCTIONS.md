# Pandas Functions Cheat Sheet

Every Pandas function and attribute used in the 16 practice files, each with a one-line definition and an example.
A short "Bonus" list of other common functions is at the end.
Pandas has hundreds of functions, so this is not every one.

```python
import pandas as pd
import numpy as np
```

---

## 1. Creating data

| Function | Definition | Example and output |
|---|---|---|
| `pd.Series()` | Makes a single column of data. | `pd.Series([85, 92, 76])` gives values `85 92 76` with index `0 1 2` |
| `pd.Series(index=)` | Gives each value a label. | `pd.Series([85, 92], index=["Rahul", "Priya"])` |
| `pd.Series(dict)` | Dictionary keys become the index. | `pd.Series({"Rahul": 85, "Priya": 92})` |
| `pd.DataFrame(dict)` | Makes a table. Keys are column names. | `pd.DataFrame({"Name": ["A", "B"], "Marks": [85, 92]})` |
| `pd.DataFrame(list of dicts)` | One dictionary per row. | `pd.DataFrame([{"Name": "A", "Marks": 85}])` |
| `pd.DataFrame(array, columns=)` | Table from a NumPy array. | `pd.DataFrame(np.array([[80, 85]]), columns=["Python", "Maths"])` |
| `pd.DataFrame(list of lists, columns=)` | Table from rows plus column names. | `pd.DataFrame([["S01", 85]], columns=["ID", "Marks"])` |

## 2. Reading and writing files

| Function | Definition | Example |
|---|---|---|
| `pd.read_csv()` | Loads a CSV file into a DataFrame. | `pd.read_csv("06_input_students_raw.csv")` |
| `read_csv(usecols=)` | Loads only the named columns. | `pd.read_csv("file.csv", usecols=["Course", "Age"])` |
| `df.to_csv()` | Saves a DataFrame to a CSV file. | `df.to_csv("out.csv")` |
| `to_csv(index=False)` | Saves without the row-number column. | `df.to_csv("out.csv", index=False)` |

## 3. Properties and inspection

| Function or attribute | Definition | Example and output |
|---|---|---|
| `.values` | The data as a NumPy array. | `pd.Series([1, 2]).values` gives `[1 2]` |
| `.index` | The row labels. | `pd.Series([1, 2]).index` gives `RangeIndex(start=0, stop=2, step=1)` |
| `.columns` | The column names. | `df.columns` gives `Index(['Name', 'Age', 'Marks'])` |
| `.dtype` / `.dtypes` | Data type of a Series / of each column. | `pd.Series([1, 2]).dtype` gives `int64` |
| `.shape` | (rows, columns). | `df.shape` gives `(4, 3)` |
| `.size` | Total number of values. | `df.size` gives `12` |
| `.ndim` | Number of dimensions (1 for Series, 2 for DataFrame). | `df.ndim` gives `2` |
| `.head(n)` | First n rows (default 5). | `df.head(2)` |
| `.tail(n)` | Last n rows (default 5). | `df.tail(2)` |
| `.info()` | Prints columns, types and non-null counts. | `df.info()` |
| `.describe()` | Statistics summary of the numeric columns. | `df.describe()` shows count, mean, std, min, quartiles, max |

## 4. Selecting data

| Syntax | Definition | Example and output |
|---|---|---|
| `df["col"]` | One column (a Series). | `df["Name"]` |
| `df[["a", "b"]]` | Several columns (a DataFrame). | `df[["Name", "Marks"]]` |
| `.loc[]` | Select by label. | `df.loc[0, "Name"]` gives `"Rahul"` |
| `.iloc[]` | Select by position. | `df.iloc[1, 2]` gives `92` |
| `.iloc[a:b]` | Rows by position (end not included). | `df.iloc[0:3]` gives the first 3 rows |
| `.loc[a:b, [cols]]` | Rows by label (end included) and chosen columns. | `df.loc[0:2, ["Name", "Marks"]]` gives 3 rows, 2 columns |
| `df[condition]` | Keep rows where the condition is True. | `df[df["Marks"] > 80]` gives Rahul, Priya, Neha |
| `&` and `\|` | AND and OR for combining conditions (each in brackets). | `df[(df["Marks"] > 80) & (df["Age"] >= 20)]` |

## 5. Statistics

| Function | Definition | Example and output |
|---|---|---|
| `.sum()` | Total. | `pd.Series([85,92,76,88,95]).sum()` gives `436` |
| `.mean()` | Average. | `pd.Series([85,92,76,88,95]).mean()` gives `87.2` |
| `.median()` | Middle value. | `pd.Series([85,92,76,88,95]).median()` gives `88.0` |
| `.max()` / `.min()` | Largest / smallest value. | `pd.Series([85,92,76]).max()` gives `92` |
| `.std()` | Standard deviation (spread of the data). | `round(pd.Series([85,92,76,88,95]).std(), 2)` gives `7.33` |
| `.sum(axis=1)` | Total across columns for each row. | `df[["Python","Maths"]].sum(axis=1)` gives one total per student |
| `.mean(axis=1)` | Average across columns for each row. | `df[["Python","Maths"]].mean(axis=1)` |
| `.idxmax()` | Index label of the largest value. | `df["Marks"].idxmax()` gives `1` |
| `.round()` | Rounds numbers. | `df.round(2)` |

## 6. Missing values

| Function | Definition | Example and output |
|---|---|---|
| `.isnull()` / `.isna()` | True where a value is missing. | `pd.Series([85, None]).isnull()` gives `[False, True]` |
| `.notnull()` / `.notna()` | True where a value is present. | `pd.Series([85, None]).notna()` gives `[True, False]` |
| `.isnull().sum()` | Missing count per column. | `df.isnull().sum()` |
| `.isnull().sum().sum()` | Total missing values in the table. | `df.isnull().sum().sum()` |
| `.dropna()` | Removes rows with missing values. | `pd.Series([85, None, 88]).dropna()` gives `[85.0, 88.0]` |
| `dropna(axis=1)` | Removes columns with missing values. | `df.dropna(axis=1)` |
| `dropna(subset=)` | Checks only the named columns. | `df.dropna(subset=["Marks"])` |
| `dropna(how=)` | `"any"` drops a row with any missing value, `"all"` only if all are missing. | `df.dropna(how="all")` |
| `dropna(thresh=n)` | Keeps rows with at least n real values. | `df.dropna(thresh=3)` |
| `.fillna()` | Replaces missing values. | `pd.Series([85, None]).fillna(0)` gives `[85.0, 0.0]` |
| `.ffill()` | Fills with the previous value. | `pd.Series([1, None, 3, None]).ffill()` gives `[1, 1, 3, 3]` |
| `.bfill()` | Fills with the next value. | `pd.Series([1, None, 3, None]).bfill()` gives `[1, 3, 3, NaN]` |
| `.mode()` | Most common value(s). | `pd.Series(["CSE","ECE","CSE"]).mode()[0]` gives `"CSE"` |

## 7. Duplicates

| Function | Definition | Example and output |
|---|---|---|
| `.duplicated()` | True for rows that repeat an earlier row. | `df.duplicated()` gives `[False, False, True]` |
| `.duplicated().sum()` | Number of duplicate rows. | `df.duplicated().sum()` gives `1` |
| `.drop_duplicates()` | Removes duplicate rows. | `df.drop_duplicates()` |
| `drop_duplicates(keep=)` | `"first"`, `"last"`, or `False` (remove all copies). | `df.drop_duplicates(keep="last")` |
| `drop_duplicates(subset=)` | Compares only the named columns. | `df.drop_duplicates(subset=["Name"])` |
| `.reset_index(drop=True)` | Renumbers rows 0, 1, 2, ... and discards the old index. | `df.reset_index(drop=True)` |

## 8. Fixing data types

| Function | Definition | Example and output |
|---|---|---|
| `.astype()` | Converts to another type. | `pd.Series(["85","90"]).astype(int)` gives `[85, 90]` |
| `pd.to_numeric()` | Converts to numbers. | `pd.to_numeric(pd.Series(["85","90"]))` gives `[85, 90]` |
| `to_numeric(errors="coerce")` | Bad values become NaN instead of an error. | `pd.to_numeric(pd.Series(["85","unknown"]), errors="coerce")` gives `[85.0, NaN]` |
| `pd.to_datetime()` | Converts to dates. | `pd.to_datetime(pd.Series(["2026-01-10"]))` gives `2026-01-10` |
| `to_datetime(errors="coerce")` | Bad dates become NaT. | `pd.to_datetime(pd.Series(["invalid"]), errors="coerce")` gives `[NaT]` |

## 9. Text cleaning (`.str`)

| Function | Definition | Example and output |
|---|---|---|
| `.str.strip()` | Removes spaces from both ends. | `pd.Series([" Rahul "]).str.strip()` gives `["Rahul"]` |
| `.str.lower()` | Lowercase. | `pd.Series(["CSE"]).str.lower()` gives `["cse"]` |
| `.str.upper()` | Uppercase. | `pd.Series([" cse "]).str.strip().str.upper()` gives `["CSE"]` |
| `.str.title()` | Capitalizes each word. | `pd.Series(["cse"]).str.title()` gives `["Cse"]` |
| `.replace()` | Swaps values using a dictionary. | `pd.Series(["Computer Science"]).replace({"Computer Science": "CSE"})` gives `["CSE"]` |

## 10. Changing columns and rows

| Function | Definition | Example and output |
|---|---|---|
| `df["new"] = ...` | Adds or overwrites a column. | `df["Total"] = df["Python"] + df["Maths"]` |
| `.apply()` | Runs a function on every value. | `df["Marks"].apply(lambda x: "Pass" if x >= 40 else "Fail")` |
| `.map()` | Replaces each value using a dictionary. | `pd.Series([True, False]).map({True: "Pass", False: "Fail"})` gives `["Pass", "Fail"]` |
| `.drop(columns=)` | Removes columns. | `df.drop(columns=["Age"])` |
| `.drop(index=)` | Removes rows. | `df.drop(index=0)` |
| `.rename(columns=)` | Renames columns. | `df.rename(columns={"Marks": "Score"})` |
| `inplace=True` | Changes the DataFrame itself instead of returning a copy. | `df.rename(columns={"Marks": "Score"}, inplace=True)` |

## 11. Sorting

| Function | Definition | Example and output |
|---|---|---|
| `.sort_values(by=)` | Sorts by a column (low to high). | `df.sort_values(by="Marks")` |
| `ascending=False` | Sorts high to low. | `df.sort_values(by="Marks", ascending=False)` |
| `by=[...]` with `ascending=[...]` | Sorts by several columns. | `df.sort_values(by=["Department","Marks"], ascending=[True, False])` |
| `.sort_index()` | Sorts by the row labels. | `df.sort_index(ascending=False)` |

## 12. Grouping and counting

| Function | Definition | Example and output |
|---|---|---|
| `.groupby()` | Splits rows into groups by a column. | `df.groupby("Department")["Marks"].mean()` gives CSE `90.5`, ECE `82.0`, ME `76.0` |
| `groupby([a, b])` | Groups by two columns. | `df.groupby(["Department","Age"])["Marks"].mean()` |
| `.agg()` | Runs several calculations at once. | `df.groupby("Department").agg({"Marks": ["mean","max"]})` |
| Named aggregation | Names the result columns. | `df.groupby("Department").agg(Average_Marks=("Marks","mean"), Total=("Student_ID","count"))` |
| `.value_counts()` | Counts how often each value appears. | `df["Department"].value_counts()` gives CSE `4`, ECE `2`, ME `2` |
| `value_counts(normalize=True)` | Gives fractions instead of counts. | `df["Department"].value_counts(normalize=True) * 100` gives CSE `50.0`, ECE `25.0`, ME `25.0` |
| `value_counts(dropna=False)` | Also counts missing values. | `df["Department"].value_counts(dropna=False)` |
| `pd.crosstab()` | Table of counts for two columns. | `pd.crosstab(df["Department"], df["Result"])` |
| `crosstab(margins=True)` | Adds totals (an "All" row and column). | `pd.crosstab(df["Department"], df["Result"], margins=True)` |

## 13. Combining tables

| Function | Definition | Example and output |
|---|---|---|
| `pd.merge(how="inner")` | Keeps only keys found in both tables. | `pd.merge(students, marks, on="Student_ID", how="inner")` gives IDs 101, 102, 103 |
| `pd.merge(how="left")` | Keeps all rows of the left table. | `... how="left"` gives IDs 101 to 104 (104 has NaN marks) |
| `pd.merge(how="right")` | Keeps all rows of the right table. | `... how="right"` gives IDs 101, 102, 103, 105 |
| `pd.merge(how="outer")` | Keeps all rows of both tables. | `... how="outer"` gives IDs 101 to 105 |
| `left_on=` / `right_on=` | Merge when the key columns have different names. | `pd.merge(a, b, left_on="Student_ID", right_on="ID")` |
| `pd.concat()` | Stacks tables on top of each other. | `pd.concat([batch_a, batch_b], ignore_index=True)` gives 4 rows |
| `concat(axis=1)` | Places tables side by side. | `pd.concat([names, scores], axis=1)` |
| `.join()` | Joins two tables by their index. | `student_names.join(student_marks)` |

---

## Bonus: other common functions

| Function | Definition | Example and output |
|---|---|---|
| `.unique()` | The distinct values. | `pd.Series(["CSE","ECE","CSE"]).unique()` gives `["CSE", "ECE"]` |
| `.nunique()` | Number of distinct values. | `pd.Series(["CSE","ECE","CSE"]).nunique()` gives `2` |
| `.corr()` | Correlation between numeric columns. | `df[["Hours","Marks"]].corr()` |
| `.cumsum()` | Running total. | `pd.Series([1,2,3]).cumsum()` gives `[1, 3, 6]` |
| `.isin()` | True where the value is in a list. | `df["Department"].isin(["CSE","ECE"])` |
| `.nlargest(n, col)` | The n rows with the largest values in a column. | `df.nlargest(3, "Marks")` |
| `.pivot_table()` | Summary table, like Excel pivot tables. | `df.pivot_table(values="Marks", index="Department", aggfunc="mean")` |
