# NumPy Practice: Topics, Definitions and Examples

This folder has 15 practice scripts on NumPy basics, with a little Pandas, Matplotlib and Seaborn.
Each topic below has a simple definition and an example taken from the files, with the file name.

```bash
pip install numpy pandas matplotlib seaborn
python 02_array_creation_and_properties.py
```

Many scripts keep older exercises commented out with `#`. Remove the `#` to run them.

---

## Contents

1. [Libraries used](#1-libraries-used)
2. [Creating arrays](#2-creating-arrays)
3. [Array properties](#3-array-properties)
4. [Indexing](#4-indexing)
5. [Slicing](#5-slicing)
6. [Boolean indexing](#6-boolean-indexing)
7. [Fancy indexing](#7-fancy-indexing)
8. [Reshape](#8-reshape)
9. [Flatten vs ravel](#9-flatten-vs-ravel)
10. [Transpose](#10-transpose)
11. [Resize](#11-resize)
12. [Broadcasting](#12-broadcasting)
13. [Arithmetic and math functions](#13-arithmetic-and-math-functions)
14. [Aggregations and axis](#14-aggregations-and-axis)
15. [Variance and standard deviation](#15-variance-and-standard-deviation)
16. [Dot product and matrix multiplication](#16-dot-product-and-matrix-multiplication)
17. [Identity, determinant and inverse](#17-identity-determinant-and-inverse)
18. [Centering and normalization](#18-centering-and-normalization)
19. [np.where, np.all and argsort](#19-npwhere-npall-and-argsort)
20. [MSE and RMSE](#20-mse-and-rmse)
21. [Mistakes to fix in the files](#21-mistakes-to-fix-in-the-files)
22. [File index](#22-file-index)

---

## 1. Libraries used

**Definition:**
- **NumPy**: fast arrays and maths.
- **Pandas**: tables (DataFrames) with named columns.
- **Matplotlib**: charts.
- **Seaborn**: nicer statistical charts, such as heatmaps, built on Matplotlib.

**Example** (`01_numpy_pandas_matplotlib_intro.py`):
```python
import numpy as np
import pandas as pd

df1 = pd.DataFrame({
    "Name":  ["Vishal", "sumit", "Aryan"],
    "Age":   [20, 21, 19],
    "Marks": [90, 56, 70]
})
print(df1[df1["Marks"] > 70])   # rows where Marks > 70 -> only Vishal
```

---

## 2. Creating arrays

**Definition:** An array is a grid of values of the same type. NumPy has functions to build one in different ways.

| Function | What it does |
|---|---|
| `np.array([...])` | array from a Python list |
| `np.zeros(shape)` | all zeros |
| `np.ones(shape)` | all ones |
| `np.arange(start, stop)` | numbers in a range (stop not included) |
| `np.linspace(a, b, n)` | n equally spaced numbers |
| `np.eye(n)` | identity matrix |
| `np.random.randint(low, high, size)` | random integers |
| `np.random.seed(n)` | makes random numbers repeatable |

**Examples:**
```python
# 02_array_creation_and_properties.py
arr  = np.zeros((5,5,5), dtype=int)     # 3D array of zeros
arr1 = np.ones((3,3), dtype=int)        # 3x3 of ones

# 09_reshape_broadcasting_tasks.py
arr = np.arange(1, 25)                  # 1, 2, ... 24

# 06_indexing_assignments.py
np.random.seed(64)
data = np.random.randint(40, 100, size=(10, 4))   # 10 students x 4 columns
```

**dtype** is the data type of the values (`int`, `float`, `float32`).
```python
# 02_array_creation_and_properties.py
arr = np.array([[10,20,30],[40,50,60],[70,80,90]], dtype=float)
```

---

## 3. Array properties

**Definition:**
- `shape`: size of each dimension, as (rows, columns, ...).
- `ndim`: number of dimensions.
- `size`: total number of elements.
- `dtype`: data type of the elements.

**Example** (`02_array_creation_and_properties.py`):
```python
marks = np.array([
    [80, 85, 90],
    [75, 80, 85],
    [90, 95, 88],
    [65, 70, 75]
])
print(marks.shape)   # (4, 3)
print(marks.ndim)    # 2
print(marks.size)    # 12
print(marks.dtype)   # int64
```

For a 3D array, `size = depth x rows x columns`. For example, `np.ones((2,3,4)).size` is 24 (`03_array_creation_exercises.py`).

---

## 4. Indexing

**Definition:** Picking one element by its position. Counting starts at 0, and negative numbers count from the end (`-1` is the last).

**Examples** (`04_indexing_slicing_boolean_fancy.py`):
```python
marks = np.array([85, 90, 75, 95, 80])
marks[0]     # 85  (first)
marks[-1]    # 80  (last)

arr = np.array([[10,20,30],[40,50,60],[70,80,90]])
arr[1, 2]    # 60  (row 1, column 2)
arr[0]       # [10 20 30]   whole first row
arr[:, 0]    # [10 40 70]   whole first column

# 3D: arr[layer, row, column]
arr3 = np.array([[[1,2,3],[4,5,6]], [[7,8,9],[10,11,12]]])
arr3[0, 1, 2]   # 6
```

---

## 5. Slicing

**Definition:** Taking a part of an array with `start:stop:step`. The stop position is not included.

**Examples** (`04_indexing_slicing_boolean_fancy.py`):
```python
arr = np.array([10, 20, 30, 40, 50, 60])
arr[1:4]    # [20 30 40]
arr[:3]     # [10 20 30]
arr[2:]     # [30 40 50 60]
arr[::2]    # [10 30 50]       every 2nd element
arr[::-1]   # [60 50 40 30 20 10]   reversed
```

2D slice (`05_student_dataset_indexing.py`):
```python
data[:3, :]    # first three students, all columns
data[:, 2]     # all Computer Science marks
```

---

## 6. Boolean indexing

**Definition:** Filtering with a condition. The condition makes an array of True/False, and only the True positions are kept. Combine conditions with `&` (and), `|` (or) and `~` (not). Each condition needs brackets.

**Examples:**
```python
# 04_indexing_slicing_boolean_fancy.py
marks = np.array([45, 85, 90, 60, 95, 70])
marks > 80            # [False True True False True False]
marks[marks > 80]     # [85 90 95]

marks = np.array([45, 60, 75, 85, 95, 100])
marks[(marks >= 60) & (marks <= 90)]   # [60 75 85]
```
```python
# 05_student_dataset_indexing.py: rows where Maths > 80 AND CS > 80
condition = (data[:, 0] > 80) & (data[:, 2] > 80)
print(data[condition])
```

---

## 7. Fancy indexing

**Definition:** Picking several specific positions at once by giving a list of indexes.

**Examples:**
```python
# 04_indexing_slicing_boolean_fancy.py
arr = np.array([10, 20, 30, 40, 50, 60])
arr[[0, 2, 4]]            # [10 30 50]

arr = np.array([[10,20,30],[40,50,60],[70,80,90]])
arr[:, [0, 2]]            # columns 0 and 2
arr[[0,1,2], [2,0,1]]     # elements (0,2),(1,0),(2,1) -> [30 40 80]

# 05_student_dataset_indexing.py
data[[0, 2, 4]]           # students 1, 3 and 5
```

---

## 8. Reshape

**Definition:** Changing the shape of an array without changing its data. The total number of elements must stay the same. `-1` means "work this dimension out automatically".

**Examples** (`07_reshape_transpose_broadcasting_notes.py`, `09_reshape_broadcasting_tasks.py`):
```python
arr = np.arange(1, 13)
arr.reshape(3, 4)       # shape (3, 4)
arr.reshape(3, -1)      # shape (3, 4)  -> columns found automatically
arr.reshape(-1, 2)      # shape (6, 2)

np.arange(1, 25).reshape(2, 3, 4)   # 1D -> 3D
```

---

## 9. Flatten vs ravel

**Definition:** Both turn a multi-dimensional array into a 1D array.
- `flatten()` always returns a **copy**. Changing it does not change the original.
- `ravel()` returns a **view** when possible. Changing it can change the original.

**Example** (`07_reshape_transpose_broadcasting_notes.py`):
```python
arr1 = np.array([[1, 2], [3, 4]])
arr2 = np.array([[1, 2], [3, 4]])

flat = arr1.flatten();  flat[0] = 100
rav  = arr2.ravel();    rav[0]  = 200

print(arr1)   # [[1 2] [3 4]]      unchanged
print(arr2)   # [[200 2] [3 4]]    changed
```

---

## 10. Transpose

**Definition:** Swaps rows and columns, so a (4, 2) array becomes (2, 4). Use `.T` or `.transpose()`.

**Examples:**
```python
# 09_reshape_broadcasting_tasks.py
arr1 = np.arange(1, 9).reshape(4, 2)
print(arr1.T)                    # shape (2, 4)

# 07_reshape_transpose_broadcasting_notes.py: 3D, reorder the axes
arr = np.arange(1, 25).reshape(2, 3, 4)
arr.transpose(1, 0, 2).shape     # (3, 2, 4)
```

---

## 11. Resize

**Definition:** Changes the shape and **can change the number of elements**. If the new shape is bigger, values repeat.
- `np.resize(arr, shape)` returns a new array.
- `arr.resize(shape)` changes the array in place.

**Examples** (`07_reshape_transpose_broadcasting_notes.py`, `09_reshape_broadcasting_tasks.py`):
```python
np.resize(np.array([1, 2, 3, 4]), (3, 3))
# [[1 2 3]
#  [4 1 2]
#  [3 4 1]]      <- values repeat to fill

np.resize(np.array([10, 20, 30]), (2, 3))
# [[10 20 30]
#  [10 20 30]]
```

---

## 12. Broadcasting

**Definition:** NumPy stretches a smaller array so it can work with a bigger one. Shapes are compared from the right. Two dimensions match if they are equal or one of them is 1.

**Examples:**
```python
# Scalar: 07_reshape_transpose_broadcasting_notes.py
np.array([10, 20, 30]) + 5          # [15 25 35]

# 2D: a row is added to every row
A = np.array([[10,20,30],[40,50,60]])
A + np.array([1, 2, 3])             # [[11 22 33] [41 52 63]]

# 2D: a column is added to every column
A + np.array([[100],[200]])         # [[110 120 130] [240 250 260]]

# 08_reshape_broadcasting_questions.py: bonus marks per subject
marks + np.array([5, 10, 15])

# 09_reshape_broadcasting_tasks.py: (2,3,4) + (3,1) -> (2,3,4)
arr1 + np.arange(1, 4).reshape(3, 1)
```

Image brightness (`07_reshape_transpose_broadcasting_notes.py`): `image + 30` adds 30 to every pixel.

---

## 13. Arithmetic and math functions

**Definition:** Operators work **element by element** on arrays of the same shape.

**Examples** (`12_math_stats_linear_algebra_notes.py`, `15_math_stats_practice_tasks.py`):
```python
a = np.array([10, 20, 30])
b = np.array([2, 4, 5])
a + b     # [12 24 35]
a - b     # [ 8 16 25]
a * b     # [20 80 150]
a / b     # [5. 5. 6.]
a ** 2    # [100 400 900]
a % b     # [0 0 0]      remainder

np.sqrt([1, 4, 9, 16])          # [1. 2. 3. 4.]
np.square([1, 4, 9, 16])
np.abs([-5, -2, 3])             # [5 2 3]
np.round([2.345, 4.678], 2)     # [2.35 4.68] (approx.)
```

---

## 14. Aggregations and axis

**Definition:** Aggregation functions turn many values into one: `sum`, `mean` (average), `median`, `max`, `min`. `argmax` and `argmin` give the **position** of the largest and smallest value.

**axis** says the direction:
- `axis=0`: down the rows, giving one result per **column** (subject).
- `axis=1`: across the columns, giving one result per **row** (student).

**Example** (`02_array_creation_and_properties.py`, `13_marks_analysis_mini_project.py`):
```python
marks = np.array([[80,85,90],[75,80,85],[90,95,88],[65,70,75]])

np.mean(marks)           # 81.5   overall average
np.max(marks)            # 95
np.min(marks)            # 65
np.mean(marks, axis=1)   # [85. 80. 91. 70.]   per student
np.mean(marks, axis=0)   # per subject
np.sum(marks, axis=1)    # [255 240 273 210]   total per student
```

Finding the topper (`10_student_analysis_stepwise.py`):
```python
total_marks = np.sum(students, axis=1)
topper_index = np.argmax(total_marks)
print("Topper: Student", topper_index + 1)   # +1 because index starts at 0
```

---

## 15. Variance and standard deviation

**Definition:**
- **Variance** is the average of the squared distances from the mean. It shows how spread out the data is.
- **Standard deviation** is the square root of the variance, so it is in the same units as the data.

**Example** (`12_math_stats_linear_algebra_notes.py`): both arrays have mean 50, but B is far more spread out.
```python
a = np.array([48, 50, 52])
b = np.array([20, 50, 80])
np.var(a)    # about 2.67   (values close together)
np.var(b)    # 600.0        (values far apart)

data = np.array([10, 20, 30, 40, 50])
np.var(data)   # 200.0
np.std(data)   # about 14.14
```

---

## 16. Dot product and matrix multiplication

**Definition:**
- **Dot product** of two vectors: multiply matching elements and add them up. The result is one number.
- **Matrix multiplication** (`@` or `np.matmul`): rows of A are combined with columns of B. A (2x3) times (3x2) gives (2x2). The inner sizes must match.
- `*` is **element-wise** multiplication and is not the same thing.

**Examples** (`12_math_stats_linear_algebra_notes.py`):
```python
A = np.array([2, 3, 4])
B = np.array([5, 6, 7])
A * B             # [10 18 28]   element-wise
np.dot(A, B)      # 56           = 10 + 18 + 28

A = np.array([[1,2],[3,4]])
B = np.array([[5,6],[7,8]])
A @ B             # [[19 22] [43 50]]
```

---

## 17. Identity, determinant and inverse

**Definition:**
- **Identity matrix** (`np.eye(n)`): 1s on the diagonal, 0s elsewhere. `A @ I = A`.
- **Determinant** (`np.linalg.det`): one number from a square matrix. If it is 0, the matrix has **no inverse** (it is singular).
- **Inverse** (`np.linalg.inv`): the matrix that gives the identity when multiplied with A. `A @ inv(A) = I`.

**Examples** (`12_math_stats_linear_algebra_notes.py`, `15_math_stats_practice_tasks.py`):
```python
A = np.array([[2, 3], [1, 4]])
np.linalg.det(A)            # 5.0
inv = np.linalg.inv(A)      # [[ 0.8 -0.6] [-0.2  0.4]]
A @ inv                     # close to the identity matrix

# Singular matrix: the second row is 2x the first
A = np.array([[1, 2], [2, 4]])
np.linalg.det(A)            # 0.0  -> inverse does not exist

# A @ I = A
A = np.array([[2, 4], [6, 8]])
A @ np.eye(2, dtype=int)    # same as A
```

---

## 18. Centering and normalization

**Definition:** Two ways to prepare data for machine learning.
- **Mean centering**: subtract each column's mean, so every column has mean 0. This uses broadcasting.
- **Min-max normalization**: scale each column to 0..1 using `(x - min) / (max - min)`.

**Examples:**
```python
# 08_reshape_broadcasting_questions.py: mean centering
data = np.array([[10,20],[20,30],[30,40]])
data - data.mean(axis=0)        # [[-10 -10] [0 0] [10 10]]

# 10_student_analysis_stepwise.py, 11_student_performance_report.py: min-max
minimum = np.min(students, axis=0)
maximum = np.max(students, axis=0)
normalized = (students - minimum) / (maximum - minimum)
```

---

## 19. np.where, np.all and argsort

**Definition:**
- `np.all(cond, axis)` is True only if **all** values are True.
- `np.where(cond, a, b)` picks `a` where the condition is True, else `b`.
- `np.argsort(arr)` gives the indexes that would sort the array. `[::-1]` reverses it to high-to-low.

**Examples** (`10_student_analysis_stepwise.py`, `11_student_performance_report.py`):
```python
# A student passes only if ALL three subjects are >= 40
passed = np.all(students >= 40, axis=1)
result = np.where(passed, "Pass", "Fail")
# -> Student 7 [35 40 38] is the only "Fail"

# Ranking from highest total to lowest
ranking = np.argsort(total)[::-1]
print("Ranking:", ranking + 1)    # [6 3 1 8 2 5 4 7]
```

---

## 20. MSE and RMSE

**Definition:** Two ways to measure how wrong a model's predictions are.
- **MSE** (Mean Squared Error): the average of the squared errors, where error = actual - predicted.
- **RMSE** (Root Mean Squared Error): the square root of MSE. It is in the same units as the data.

Smaller is better.

**Example** (`14_mse_rmse.py`, `15_math_stats_practice_tasks.py`):
```python
actual    = np.array([100, 200, 300, 400])
predicted = np.array([ 90, 210, 280, 420])

errors         = actual - predicted        # [ 10 -10  20 -20]
squared_errors = errors ** 2               # [100 100 400 400]
mse  = np.mean(squared_errors)             # 250.0
rmse = np.sqrt(mse)                        # about 15.81
```

---

## 21. Mistakes to fix in the files

| File | Problem | Fix |
|---|---|---|
| `03_array_creation_exercises.py` | `np.eye((4,4))` is wrong | `np.eye(4)` |
| `03_array_creation_exercises.py` | Exercise 1 uses random numbers instead of 10 to 100 in steps of 10 | `np.arange(10, 101, 10)` |
| `03_array_creation_exercises.py` | Exercise 5 asks for float32 but uses `float` | `dtype=np.float32` |
| `06_indexing_assignments.py` | "Second row, fourth column" uses `arr[1,4]`, which is the 5th column | `arr[1, 3]` |
| `10_student_analysis_stepwise.py` | `dtype=np.int32` in `np.mean` cuts off the decimals | remove `dtype` |
| `15_math_stats_practice_tasks.py` | Task 2 prints `np.size` instead of the sum | `np.sum(arr)` |
| `15_math_stats_practice_tasks.py` | Task 6 reshapes the same array two ways | use two separate arrays |
| `15_math_stats_practice_tasks.py` | Task 7 says 3x3 but uses 2x2 | `np.eye(3)` with a 3x3 matrix |
| `15_math_stats_practice_tasks.py` | Task 8 prints only the inverse | add `np.linalg.det(arr)` |

---

## 22. File index

| # | File | Topics |
|---|------|--------|
| 01 | `01_numpy_pandas_matplotlib_intro.py` | Libraries, DataFrame filter, bar chart, heatmap |
| 02 | `02_array_creation_and_properties.py` | Section 2, Section 3, Section 14 |
| 03 | `03_array_creation_exercises.py` | Section 2, Section 3 |
| 04 | `04_indexing_slicing_boolean_fancy.py` | Section 4 to Section 7 |
| 05 | `05_student_dataset_indexing.py` | Section 4 to Section 7 on a student dataset |
| 06 | `06_indexing_assignments.py` | Section 4 to Section 7 |
| 07 | `07_reshape_transpose_broadcasting_notes.py` | Section 8 to Section 12, Section 18 |
| 08 | `08_reshape_broadcasting_questions.py` | Section 8, Section 10, Section 12, Section 18 |
| 09 | `09_reshape_broadcasting_tasks.py` | Section 8 to Section 12 |
| 10 | `10_student_analysis_stepwise.py` | Section 14, Section 18, Section 19 |
| 11 | `11_student_performance_report.py` | Section 14, Section 18, Section 19 |
| 12 | `12_math_stats_linear_algebra_notes.py` | Section 13 to Section 17 |
| 13 | `13_marks_analysis_mini_project.py` | Section 3, Section 14, Section 15 |
| 14 | `14_mse_rmse.py` | Section 20 |
| 15 | `15_math_stats_practice_tasks.py` | Section 13 to Section 17, Section 20 |
