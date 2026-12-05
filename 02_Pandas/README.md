# Pandas Practice: Topics, Definitions and Examples

This folder has 16 practice scripts on Pandas, plus the CSV files they read and write.
Each topic below has a simple definition and an example taken from the files, with the file name.
See `PANDAS_FUNCTIONS.md` for a quick list of every function with a one-line definition.

```bash
pip install pandas numpy
python 07_student_performance_report_dataframe.py
```

Run the scripts from inside this folder, because they read and write CSV files by name.
Many scripts keep older exercises commented out with `#`. Remove the `#` to run them.

---

## Contents

1. [Series vs DataFrame](#1-series-vs-dataframe)
2. [Creating a Series](#2-creating-a-series)
3. [Series properties](#3-series-properties)
4. [loc and iloc](#4-loc-and-iloc)
5. [Series maths and statistics](#5-series-maths-and-statistics)
6. [Filtering a Series](#6-filtering-a-series)
7. [Missing values in a Series](#7-missing-values-in-a-series)
8. [Creating a DataFrame](#8-creating-a-dataframe)
9. [DataFrame properties and inspection](#9-dataframe-properties-and-inspection)
10. [Selecting columns and rows](#10-selecting-columns-and-rows)
11. [Filtering a DataFrame](#11-filtering-a-dataframe)
12. [Adding columns](#12-adding-columns)
13. [apply, map and row-wise calculations](#13-apply-map-and-row-wise-calculations)
14. [Dropping and renaming](#14-dropping-and-renaming)
15. [Reading and writing CSV](#15-reading-and-writing-csv)
16. [Missing values in a DataFrame](#16-missing-values-in-a-dataframe)
17. [Duplicates](#17-duplicates)
18. [Fixing data types](#18-fixing-data-types)
19. [Cleaning text](#19-cleaning-text)
20. [Sorting](#20-sorting)
21. [GroupBy and agg](#21-groupby-and-agg)
22. [value_counts and crosstab](#22-value_counts-and-crosstab)
23. [Merge, concat and join](#23-merge-concat-and-join)
24. [Mistakes to fix in the files](#24-mistakes-to-fix-in-the-files)
25. [File index](#25-file-index)

---

## 1. Series vs DataFrame

**Definition:**
- **Series**: a single column of data with an index (labels).
- **DataFrame**: a table of rows and columns. Each column is a Series.

```python
import pandas as pd
import numpy as np
```

---

## 2. Creating a Series

**Definition:** `pd.Series()` makes a Series from a list or a dictionary. The `index` argument gives each value a label.

**Examples** (`01_series_basics_and_missing_values.py`):
```python
marks = [85, 92, 76, 88]
s = pd.Series(marks)                                          # index 0, 1, 2, 3
s = pd.Series(marks, index=["Rahul", "Priya", "Aman", "Neha"])  # named index

# From a dictionary: keys become the index
s = pd.Series({"Rahul": 85, "Priya": 92, "Aman": 76, "Neha": 88})
```

---

## 3. Series properties

**Definition:** `values` (the data), `index` (the labels), `dtype` (data type), `shape`, `size`, `ndim`.

**Example** (`01_series_basics_and_missing_values.py`):
```python
print(s.values)   # [85 92 76 88]
print(s.index)    # Index(['Rahul', 'Priya', 'Aman', 'Neha'])
print(s.dtype)    # int64
print(s.shape)    # (4,)
print(s.size)     # 4
print(s.ndim)     # 1
```

---

## 4. loc and iloc

**Definition:**
- `loc` selects by **label** (the index name). With a slice, the end label is included.
- `iloc` selects by **position** (0, 1, 2, ...). With a slice, the end position is not included.

**Examples** (`01_series_basics_and_missing_values.py`, `03_series_practice_questions.py`):
```python
s.loc["Priya"]    # 92   by label
s.iloc[0]         # 85   by position
s.iloc[0:3]       # Rahul, Priya, Aman   (first three)

b = pd.Series([50, 60, 70], index=["A", "B", "C"])
b.iloc[2]         # 70   third element
```

---

## 5. Series maths and statistics

**Definition:** Operators work on every value. Statistics functions turn the Series into one number.

**Examples** (`01_series_basics_and_missing_values.py`):
```python
marks = pd.Series([85, 92, 76, 88])
marks + 5          # [90 97 81 93]
marks * 2          # [170 184 152 176]

marks = pd.Series([85, 92, 76, 88, 95])
marks.sum()        # 436
marks.mean()       # 87.2
marks.median()     # 88.0
marks.max()        # 95
marks.min()        # 76
round(marks.std(), 2)   # standard deviation, 7.33
```

---

## 6. Filtering a Series

**Definition:** Put a condition inside `[]`. Only the True positions are kept.

**Examples** (`01_series_basics_and_missing_values.py`, `02_student_marks_series_report.py`):
```python
marks = pd.Series([85, 92, 76, 88, 65],
                  index=["Rahul", "Priya", "Aman", "Neha", "Rohit"])
marks[marks > 80]        # Rahul 85, Priya 92, Neha 88
```

Pass/fail with a list comprehension (`02_student_marks_series_report.py`, `05_student_marks_series_analyzer.py`):
```python
result = pd.Series(
    ["Pass" if mark >= 40 else "Fail" for mark in marks],
    index=marks.index
)
(result == "Pass").sum()     # count of passes
```

---

## 7. Missing values in a Series

**Definition:** Missing data shows up as `NaN` (not a number).
- `isnull()`: True where the value is missing.
- `dropna()`: removes missing values.
- `fillna(x)`: replaces missing values with `x`.

**Example** (`01_series_basics_and_missing_values.py`):
```python
marks = pd.Series([85, 92, None, 88, None])
marks.isnull().sum()              # 2
marks.dropna()                    # [85.0, 92.0, 88.0]
marks.fillna(marks.mean())        # missing values become 88.33
```

---

## 8. Creating a DataFrame

**Definition:** `pd.DataFrame()` builds a table from several kinds of data.

**Examples** (`06_dataframe_basics_and_csv_io.py`, `16_college_performance_analytics_dashboard.py`):
```python
# From a dictionary (keys are column names)
df = pd.DataFrame({
    "Name":  ["Rahul", "Priya", "Aman", "Neha"],
    "Age":   [20, 21, 19, 20],
    "Marks": [85, 92, 76, 88]
})

# From a list of dictionaries (one dictionary per row)
pd.DataFrame([{"Name": "Rahul", "Marks": 85}, {"Name": "Priya", "Marks": 92}])

# From a NumPy array, naming the columns
marks = np.array([[80, 85, 90], [75, 80, 85]])
pd.DataFrame(marks, columns=["Python", "Maths", "Statistics"])

# From a list of lists, with column names
pd.DataFrame(data, columns=["Student_ID", "Name", "Department", "Age", "Marks", "Attendance"])
```

---

## 9. DataFrame properties and inspection

**Definition:**
- Properties: `shape`, `size`, `ndim`, `columns`, `index`, `dtypes`.
- `head(n)`: first n rows (default 5). `tail(n)`: last n rows.
- `info()`: structure, data types and non-null counts.
- `describe()`: statistics summary (count, mean, std, min, quartiles, max).

**Example** (`06_dataframe_basics_and_csv_io.py`, `09_college_students_dataframe_task.py`):
```python
df.shape       # (4, 3)
df.size        # 12
df.columns     # Index(['Name', 'Age', 'Marks'])
df.head(2)     # first 2 rows
df.tail(2)     # last 2 rows
df.info()
df.describe()
```

---

## 10. Selecting columns and rows

**Definition:** `df["col"]` gives one column (a Series). `df[["a", "b"]]` gives several columns (a DataFrame). `loc` and `iloc` select rows, as in Section 4.

**Examples** (`06_dataframe_basics_and_csv_io.py`):
```python
df["Name"]                    # one column
df[["Name", "Marks"]]         # two columns
df.loc[0]                     # row with label 0
df.loc[0, "Name"]             # "Rahul"
df.iloc[1, 2]                 # 92   row 1, column 2
df.iloc[0:3]                  # first three rows
df.loc[0:2, ["Name", "Marks"]]   # rows 0 to 2 (end included), two columns
```

---

## 11. Filtering a DataFrame

**Definition:** Use a condition inside `df[...]`. Combine conditions with `&` (and) and `|` (or). Each condition needs brackets.

**Examples** (`06_dataframe_basics_and_csv_io.py`, `07_student_performance_report_dataframe.py`):
```python
df[df["Marks"] > 80]                              # one condition
df[(df["Marks"] > 80) & (df["Age"] >= 20)]        # AND
df[(df["Marks"] > 90) | (df["Age"] == 19)]        # OR
high_performers = df[df["Average"] > 80]
```

---

## 12. Adding columns

**Definition:** Assign to a new column name to add it.

**Examples** (`06_dataframe_basics_and_csv_io.py`, `09_college_students_dataframe_task.py`):
```python
# From a list comprehension
df["Result"] = ["Pass" if marks >= 40 else "Fail" for marks in df["Marks"]]

# Calculated column
df["Total"] = df["Python_Marks"] + df["Maths_Marks"] + df["ML_Marks"]
df["Average"] = df["Total"] / 3

# Constant column (same value in every row)
df["Department"] = "CSE"
```

---

## 13. apply, map and row-wise calculations

**Definition:**
- `apply(func)`: runs a function on every value of a column. `lambda` is a short one-line function.
- `map(dict)`: replaces each value using a dictionary.
- `sum(axis=1)` / `mean(axis=1)`: calculates across the columns of each row. `axis=0` works down each column.
- `idxmax()`: index label of the largest value.

**Examples:**
```python
# 07_student_performance_report_dataframe.py
subjects = ["Python", "Maths", "Statistics"]
df["Total"]   = df[subjects].sum(axis=1)
df["Average"] = df[subjects].mean(axis=1)
df["Result"]  = df["Average"].apply(lambda x: "Pass" if x >= 40 else "Fail")

topper_index = df["Total"].idxmax()
topper = df.loc[topper_index, "Name"]

# 09_college_students_dataframe_task.py: True/False -> Pass/Fail
df["Result"] = df["Result"].map({True: "Pass", False: "Fail"})

# 07_student_performance_report_dataframe.py: round every number to 2 decimals
print(df.round(2))
```

---

## 14. Dropping and renaming

**Definition:**
- `drop(columns=[...])` removes columns. `drop(index=...)` removes rows.
- `rename(columns={old: new})` changes column names.
- Most of these return a new DataFrame, so assign the result back (`df = df.drop(...)`) or use `inplace=True`.

**Examples** (`06_dataframe_basics_and_csv_io.py`, `09_college_students_dataframe_task.py`):
```python
df = df.drop(columns=["Department"])
df = df.drop(index=0)
df = df.drop(columns=["Age", "Percentage"])

df = df.rename(columns={"Name": "Student_Name", "Marks": "Total_Marks"})

df.rename(columns={"Python_Marks": "Python_Score"}, inplace=True)
```

---

## 15. Reading and writing CSV

**Definition:**
- `pd.read_csv("file.csv")` loads a CSV file into a DataFrame. `usecols` loads only the columns you name.
- `df.to_csv("file.csv", index=False)` saves a DataFrame. `index=False` stops the row numbers being saved as an extra column.

**Examples:**
```python
# 06_dataframe_basics_and_csv_io.py
df = pd.read_csv("06_input_students_raw.csv", usecols=["Course", "Age"])
df.to_csv("06_output_course_age.csv", index=False)

# 14_department_performance_analyzer_project.py
department_report.to_csv("14_output_department_report.csv")   # keeps the Department index
```

---

## 16. Missing values in a DataFrame

**Definition:**
- Detect: `isnull()` / `isna()` (True if missing) and `notnull()` / `notna()` (the opposite).
- Count: `df.isnull().sum()` per column, `df.isnull().sum().sum()` for the total.
- Drop: `dropna()` removes rows. Options: `axis=1` (drop columns), `subset=[...]` (check only some columns), `how="any"/"all"`, `thresh=n` (keep rows with at least n real values).
- Fill: `fillna(value)`, or with the mean, median or mode. `ffill()` copies the previous value forward. `bfill()` copies the next value backward.

**Examples** (`10_data_cleaning_notes.py`, `11_data_cleaning_messy_students.py`, `12_data_cleaning_student_dataset_task.py`):
```python
df.isnull().sum()                        # missing count per column
df.dropna(subset=["Marks"])              # drop rows where Marks is missing

# Fill with the mean
mean_marks = pd.to_numeric(df["Marks"], errors="coerce").mean()
df["Marks"] = pd.to_numeric(df["Marks"], errors="coerce").fillna(mean_marks)

# Fill with the median (used in the cleaning projects)
df["Age"] = df["Age"].fillna(df["Age"].median())

# Fill text with the most common value
df["Department"] = df["Department"].fillna(df["Department"].mode()[0])
```

---

## 17. Duplicates

**Definition:**
- `duplicated()`: True for rows that repeat an earlier row.
- `drop_duplicates()`: removes repeated rows.
- `keep="first"` (default), `keep="last"` or `keep=False` (remove all copies).
- `subset=[...]` checks only some columns.

**Example** (`10_data_cleaning_notes.py`, `11_data_cleaning_messy_students.py`):
```python
df.duplicated().sum()                    # number of duplicate rows
df = df.drop_duplicates()
df = df.drop_duplicates(subset=["Name"])
df = df.reset_index(drop=True)           # renumber the rows 0, 1, 2, ...
```

In `11_data_cleaning_messy_students.py`, `" Rahul "` and `"Rahul "` look different until the spaces are stripped. After that they are duplicates and one is removed.

---

## 18. Fixing data types

**Definition:**
- `astype(int)`: converts to a type. It fails if a value cannot be converted.
- `pd.to_numeric(x, errors="coerce")`: converts to numbers. Bad values (like `"Absent"`) become `NaN` instead of causing an error.
- `pd.to_datetime(x, errors="coerce")`: converts to dates. Bad values become `NaT`.

**Examples** (`10_data_cleaning_notes.py`, `12_data_cleaning_student_dataset_task.py`):
```python
pd.Series(["85", "90", "78"]).astype(int)                       # [85 90 78]
pd.to_numeric(pd.Series(["85", "90", "unknown", "78"]), errors="coerce")
# [85.0, 90.0, NaN, 78.0]

pd.to_datetime(pd.Series(["2026-01-10", "invalid"]), errors="coerce")
# [2026-01-10, NaT]

for col in ["Age", "Marks", "Attendance"]:
    df[col] = pd.to_numeric(df[col], errors="coerce")
```

---

## 19. Cleaning text

**Definition:** The `.str` accessor runs string functions on a whole column.
- `str.strip()`: removes extra spaces at the start and end.
- `str.lower()`, `str.upper()`, `str.title()`: changes the letter case.
- `replace({old: new})`: swaps values using a dictionary.

**Examples** (`10_data_cleaning_notes.py`, `11_data_cleaning_messy_students.py`):
```python
df["Name"] = df["Name"].str.strip().str.title()          # " rahul " -> "Rahul"
df["Department"] = df["Department"].str.strip().str.upper()   # " ECE " -> "ECE"
df["Department"] = df["Department"].replace({"Computer Science": "CSE"})
```

---

## 20. Sorting

**Definition:**
- `sort_values(by=...)`: sorts by a column. `ascending=False` gives high to low. Pass lists to sort by several columns.
- `sort_index()`: sorts by the row labels.

**Examples** (`13_sorting_groupby_merge_notes.py`, `15_sorting_groupby_merge_practice.py`):
```python
df.sort_values(by="Marks")                           # low to high
df.sort_values(by="Marks", ascending=False)          # high to low
df.sort_values(by=["Department", "Marks"], ascending=[True, False])
df.sort_index(ascending=False)

# Top 3 students (14_department_performance_analyzer_project.py)
top_students = df.sort_values(by="Marks", ascending=False)
top_students[["Name", "Department", "Marks"]].head(3)
```

---

## 21. GroupBy and agg

**Definition:**
- `groupby("col")`: splits the rows into groups by that column, so you can calculate per group.
- `agg()`: runs several calculations at once. **Named aggregation** (`NewName=("column", "function")`) gives readable result column names.

**Examples** (`13_sorting_groupby_merge_notes.py`, `14_department_performance_analyzer_project.py`):
```python
df.groupby("Department")["Marks"].mean()      # CSE 90.5, ECE 82.0, ME 76.0
df.groupby("Department")["Marks"].max()

df.groupby(["Department", "Age"])["Marks"].mean()    # group by two columns

# Different calculations on different columns
df.groupby("Department").agg({
    "Marks": ["mean", "max"],
    "Age": ["mean", "min"],
    "Student_ID": "count"
})

# Named aggregation
department_report = df.groupby("Department").agg(
    Average_Marks  = ("Marks", "mean"),
    Highest_Marks  = ("Marks", "max"),
    Lowest_Marks   = ("Marks", "min"),
    Total_Students = ("Student_ID", "count")
)
```

---

## 22. value_counts and crosstab

**Definition:**
- `value_counts()`: counts how often each value appears. `normalize=True` gives fractions (multiply by 100 for percentages). `dropna=False` also counts missing values.
- `pd.crosstab(a, b)`: a table counting how often each pair of values appears. `margins=True` adds totals.

**Examples** (`13_sorting_groupby_merge_notes.py`, `14_department_performance_analyzer_project.py`, `16_college_performance_analytics_dashboard.py`):
```python
df["Department"].value_counts()                           # CSE 4, ECE 2, ME 2
df["Department"].value_counts(normalize=True) * 100       # CSE 50.0, ECE 25.0, ME 25.0
df["Department"].value_counts().sort_index()              # sorted by name

pd.crosstab(df["Department"], df["Result"])               # department x Pass/Fail
pd.crosstab(df["Department"], df["Result"], margins=True) # adds an "All" row and column
```

---

## 23. Merge, concat and join

**Definition:**
- `pd.merge(a, b, on="key", how=...)`: joins two tables on a shared column, like a SQL join.
  - `inner`: only keys in both tables.
  - `left`: all rows from the left table.
  - `right`: all rows from the right table.
  - `outer`: all rows from both tables.
  - `left_on=` / `right_on=`: use when the key columns have different names.
- `pd.concat([a, b])`: stacks tables on top of each other (`axis=0`) or side by side (`axis=1`). `ignore_index=True` renumbers the rows.
- `a.join(b)`: joins two tables by their **index**.

**Example** (`13_sorting_groupby_merge_notes.py`): `students` has IDs 101 to 104 and `marks` has IDs 101, 102, 103, 105.
```python
pd.merge(students, marks, on="Student_ID", how="inner")   # 101, 102, 103
pd.merge(students, marks, on="Student_ID", how="left")    # 101, 102, 103, 104 (104 has NaN marks)
pd.merge(students, marks, on="Student_ID", how="right")   # 101, 102, 103, 105 (105 has NaN name)
pd.merge(students, marks, on="Student_ID", how="outer")   # 101, 102, 103, 104, 105

pd.concat([batch_a, batch_b], ignore_index=True)          # 4 rows
pd.concat([names, scores], axis=1)                        # side by side

student_names.join(student_marks)                         # joined by index 101, 102, 103
```

Merging fees into the college dataset (`16_college_performance_analytics_dashboard.py`):
```python
final_df = pd.merge(df, fees_df, on="Student_ID", how="inner")
```

---

## 24. Mistakes to fix in the files

| File | Problem | Fix |
|---|---|---|
| `03_series_practice_questions.py` | Q5 asks to count missing values but prints `b.min()` | `b.isnull().sum()` |
| `06_dataframe_basics_and_csv_io.py`, `08_dataframe_quick_practice.py`, `09_college_students_dataframe_task.py` | `print(df.to_csv(...))` prints `None`, because `to_csv` saves the file and returns nothing | call `df.to_csv(...)` without `print` |
| `08_dataframe_quick_practice.py` | The column name `"age "` has a trailing space | `"age"` |
| `12_data_cleaning_student_dataset_task.py` | The dataset has no duplicate row, although the task asks for one | add a repeated row, such as a copy of one student |
| `12_data_cleaning_student_dataset_task.py` | The Attendance column is filled with the median twice | remove the repeated line |
| `15_sorting_groupby_merge_practice.py` | The "top students" step sorts low to high, so `head(3)` shows the lowest 3 | add `ascending=False` |
| `16_college_performance_analytics_dashboard.py` | `df.groupby("Department").value_counts()` counts every row separately | `df["Department"].value_counts()` |
| `16_college_performance_analytics_dashboard.py` | `final_df.to_csv(...)` has no `index=False`, so the CSV gets an extra unnamed index column | add `index=False` |
| `10_data_cleaning_notes.py` | The `replace` keys `"Computer Science"` and `"Electronics"` do not match any value in the data | use keys that exist, or remove the step |

---

## 25. File index

| # | Script | Topics |
|---|--------|--------|
| 01 | `01_series_basics_and_missing_values.py` | Sections 2 to 7 |
| 02 | `02_student_marks_series_report.py` | Sections 5, 6 (student marks Series report) |
| 03 | `03_series_practice_questions.py` | Sections 2, 4, 5, 7 |
| 04 | `04_series_methods_cheatsheet.py` | Quick list of Series methods |
| 05 | `05_student_marks_series_analyzer.py` | Sections 2 to 7 (Series analyzer task) |
| 06 | `06_dataframe_basics_and_csv_io.py` | Sections 8 to 12, 14, 15 |
| 07 | `07_student_performance_report_dataframe.py` | Sections 11, 13 (student performance report) |
| 08 | `08_dataframe_quick_practice.py` | Sections 10, 11, 14, 15 |
| 09 | `09_college_students_dataframe_task.py` | Sections 9, 11, 12, 13, 14, 15 |
| 10 | `10_data_cleaning_notes.py` | Sections 16 to 19 |
| 11 | `11_data_cleaning_messy_students.py` | Sections 16 to 19 (cleaning project) |
| 12 | `12_data_cleaning_student_dataset_task.py` | Sections 16 to 19 (cleaning task) |
| 13 | `13_sorting_groupby_merge_notes.py` | Sections 20 to 23 |
| 14 | `14_department_performance_analyzer_project.py` | Sections 20 to 22 (mini project) |
| 15 | `15_sorting_groupby_merge_practice.py` | Sections 20 to 23 (practice exercises) |
| 16 | `16_college_performance_analytics_dashboard.py` | Sections 20 to 23 (analytics dashboard) |

| CSV | Used by |
|---|---|
| `06_input_students_raw.csv` | Input data read by script 06 |
| `06_output_course_age.csv` | Output of script 06 |
| `08_output_students.csv` | Output of script 08 |
| `09_output_college_students.csv` | Output of script 09 |
| `11_output_cleaned_students.csv` | Output of script 11 |
| `12_output_final_students.csv` | Output of script 12 |
| `14_output_student_analysis.csv` | Output of script 14 |
| `14_output_department_report.csv` | Output of script 14 |
| `15_output_department_average.csv` | Output of script 15 |
| `15_output_student_final_report.csv` | Output of script 15 |
| `16_output_final_dataset_with_fees.csv` | Output of script 16 |
| `16_output_college_performance_dataset.csv` | Dataset saved by script 16 (the save line is commented out) |
