# NumPy Functions Cheat Sheet

Every NumPy function and attribute used in the 15 practice files, each with a one-line definition and an example.
A short "Bonus" list of other common functions is at the end.
NumPy has thousands of functions, so this is not every one.

```python
import numpy as np
```

---

## 1. Array creation

| Function | Definition | Example and output |
|---|---|---|
| `np.array()` | Makes an array from a list. | `np.array([1, 2, 3])` gives `[1 2 3]` |
| `np.zeros()` | Array filled with 0. | `np.zeros((2, 3))` gives `[[0. 0. 0.] [0. 0. 0.]]` |
| `np.ones()` | Array filled with 1. | `np.ones((2, 2), dtype=int)` gives `[[1 1] [1 1]]` |
| `np.arange()` | Numbers in a range (stop not included). | `np.arange(1, 6)` gives `[1 2 3 4 5]` |
| `np.linspace()` | N equally spaced numbers between two values (both included). | `np.linspace(0, 10, 6)` gives `[ 0.  2.  4.  6.  8. 10.]` |
| `np.eye()` | Identity matrix (1s on the diagonal). | `np.eye(3)` gives `[[1. 0. 0.] [0. 1. 0.] [0. 0. 1.]]` |
| `np.random.randint()` | Random integers in a range (stop not included). | `np.random.randint(1, 10, 3)` gives something like `[4 7 2]` |
| `np.random.seed()` | Makes random numbers repeat the same way every run. | `np.random.seed(64)` |

## 2. Array properties

| Attribute or function | Definition | Example and output |
|---|---|---|
| `arr.shape` / `np.shape()` | Size of each dimension. | `np.ones((2,3)).shape` gives `(2, 3)` |
| `arr.ndim` | Number of dimensions. | `np.ones((2,3)).ndim` gives `2` |
| `arr.size` / `np.size()` | Total number of elements. | `np.ones((2,3,4)).size` gives `24` |
| `arr.dtype` | Data type of the elements. | `np.array([1, 2]).dtype` gives `int64` |
| `dtype=` argument | Sets the data type when creating an array. | `np.array([10, 20], dtype=float)` gives `[10. 20.]` |

## 3. Indexing and selecting

These use `[]` syntax, not function names.

| Syntax | Definition | Example and output |
|---|---|---|
| `arr[i]` | One element by position (starts at 0). | `np.array([10,20,30])[0]` gives `10` |
| `arr[-1]` | Last element. | `np.array([10,20,30])[-1]` gives `30` |
| `arr[r, c]` | Element of a 2D array. | `np.array([[1,2],[3,4]])[1, 0]` gives `3` |
| `arr[a:b]` | Slice from a up to b (b not included). | `np.array([10,20,30,40])[1:3]` gives `[20 30]` |
| `arr[::-1]` | Reverse the array. | `np.array([1,2,3])[::-1]` gives `[3 2 1]` |
| `arr[:, j]` | One whole column. | `np.array([[1,2],[3,4]])[:, 1]` gives `[2 4]` |
| `arr[condition]` | Boolean indexing: keep only the True positions. | `a = np.array([45,85,90]); a[a > 80]` gives `[85 90]` |
| `arr[[i, j]]` | Fancy indexing: pick several positions at once. | `np.array([10,20,30,40])[[0, 2]]` gives `[10 30]` |
| `&`, `\|`, `~` | And, or, not for combining conditions. | `a[(a > 50) & (a < 90)]` gives `[85]` |

## 4. Reshaping

| Function | Definition | Example and output |
|---|---|---|
| `arr.reshape()` | Changes the shape and keeps the same elements. | `np.arange(1,7).reshape(2,3)` gives `[[1 2 3] [4 5 6]]` |
| `reshape(-1)` | `-1` lets NumPy work out that dimension. | `np.arange(1,7).reshape(-1, 2).shape` gives `(3, 2)` |
| `arr.flatten()` | Turns the array into 1D and always returns a copy. | `np.array([[1,2],[3,4]]).flatten()` gives `[1 2 3 4]` |
| `arr.ravel()` | Turns the array into 1D and returns a view when possible. | `np.array([[1,2],[3,4]]).ravel()` gives `[1 2 3 4]` |
| `arr.T` | Transpose: swaps rows and columns. | `np.array([[1,2,3],[4,5,6]]).T` gives `[[1 4] [2 5] [3 6]]` |
| `arr.transpose()` | Same as `.T`, and can reorder axes of a 3D array. | `np.ones((2,3,4)).transpose(1,0,2).shape` gives `(3, 2, 4)` |
| `np.resize()` | New array of any size. Values repeat if it is bigger. | `np.resize([1,2,3], (2,3))` gives `[[1 2 3] [1 2 3]]` |
| `arr.resize()` | Resizes in place. Extra spots are filled with 0. | `a = np.array([1,2,3,4]); a.resize((2,3))` gives `[[1 2 3] [4 0 0]]` |

## 5. Math operations

| Function | Definition | Example and output |
|---|---|---|
| `+ - * / ** %` | Element-wise arithmetic on arrays. | `np.array([10,20]) + np.array([1,2])` gives `[11 22]` |
| `np.sqrt()` | Square root of each element. | `np.sqrt([1, 4, 9, 16])` gives `[1. 2. 3. 4.]` |
| `np.square()` | Square of each element. | `np.square([1, 2, 3])` gives `[1 4 9]` |
| `np.abs()` | Absolute value (removes the minus sign). | `np.abs([-5, -2, 3])` gives `[5 2 3]` |
| `np.round()` | Rounds to a given number of decimals. | `np.round([2.3456, 4.6789], 2)` gives `[2.35 4.68]` |

## 6. Statistics and aggregation

Add `axis=0` for one result per column, or `axis=1` for one result per row.

| Function | Definition | Example and output |
|---|---|---|
| `np.sum()` | Total of all values. | `np.sum([10,20,30,40,50])` gives `150` |
| `np.mean()` | Average. | `np.mean([10,20,30,40,50])` gives `30.0` |
| `np.median()` | Middle value when sorted. | `np.median([12,15,18,20,25])` gives `18.0` |
| `np.max()` | Largest value. | `np.max([12,15,18])` gives `18` |
| `np.min()` | Smallest value. | `np.min([12,15,18])` gives `12` |
| `np.argmax()` | Position of the largest value. | `np.argmax([80,85,90,75,70])` gives `2` |
| `np.argmin()` | Position of the smallest value. | `np.argmin([80,85,90,75,70])` gives `4` |
| `np.var()` | Variance: average squared distance from the mean. | `np.var([10,20,30,40,50])` gives `200.0` |
| `np.std()` | Standard deviation: square root of the variance. | `np.std([10,20,30,40,50])` gives about `14.14` |
| `arr.mean()` / `arr.sum()` | The same functions written as array methods. | `np.array([[1,2],[3,4]]).sum(axis=1)` gives `[3 7]` |

**axis example:**
```python
m = np.array([[80, 85, 90],
              [75, 80, 85]])
np.mean(m, axis=0)   # [77.5 82.5 87.5]   per column
np.mean(m, axis=1)   # [85. 80.]          per row
```

## 7. Linear algebra

| Function | Definition | Example and output |
|---|---|---|
| `np.dot()` / `arr.dot()` | Dot product: multiply matching elements, then add. | `np.dot([2,3,4], [5,6,7])` gives `56` |
| `@` / `np.matmul()` | Matrix multiplication. | `np.array([[1,2],[3,4]]) @ np.array([[5,6],[7,8]])` gives `[[19 22] [43 50]]` |
| `np.linalg.det()` | Determinant of a square matrix. | `np.linalg.det(np.array([[2,3],[1,4]]))` gives about `5.0` |
| `np.linalg.inv()` | Inverse of a matrix. It fails if the determinant is 0. | `np.linalg.inv(np.array([[2,3],[1,4]]))` gives `[[ 0.8 -0.6] [-0.2  0.4]]` |

## 8. Logic and sorting

| Function | Definition | Example and output |
|---|---|---|
| `np.where()` | Picks one value where a condition is True, another where it is False. | `np.where(np.array([40,60,35]) >= 40, "Pass", "Fail")` gives `['Pass' 'Pass' 'Fail']` |
| `np.all()` | True only if all values are True. | `np.all(np.array([[85,78],[35,40]]) >= 40, axis=1)` gives `[ True False]` |
| `np.argsort()` | Positions that would sort the array. | `np.argsort([30, 10, 20])` gives `[1 2 0]` |
| `np.argsort()[::-1]` | Positions that sort from high to low (used for ranking). | `np.argsort([30, 10, 20])[::-1]` gives `[0 2 1]` |

---

## Bonus: other common functions

| Function | Definition | Example and output |
|---|---|---|
| `np.any()` | True if at least one value is True. | `np.any([False, True])` gives `True` |
| `np.sort()` | Returns a sorted copy. | `np.sort([3, 1, 2])` gives `[1 2 3]` |
| `np.unique()` | Sorted unique values. | `np.unique([1,2,2,3,3,3])` gives `[1 2 3]` |
| `np.concatenate()` | Joins arrays together. | `np.concatenate([[1,2],[3,4]])` gives `[1 2 3 4]` |
| `np.cumsum()` | Running total. | `np.cumsum([1,2,3,4])` gives `[ 1  3  6 10]` |
| `np.prod()` | Product of all values. | `np.prod([1,2,3,4])` gives `24` |
