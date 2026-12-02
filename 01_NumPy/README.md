# NumPy Practice

Practice scripts for NumPy basics, with a little Pandas, Matplotlib and Seaborn. They go from array creation to statistics, linear algebra and simple ML error metrics.

## Requirements

```bash
pip install numpy pandas matplotlib seaborn
```

Only `01_numpy_pandas_matplotlib_intro.py` needs pandas, matplotlib and seaborn. The rest need only NumPy.

## Run

```bash
python 02_array_creation_and_properties.py
```

Many scripts keep older exercises commented out. Remove the `#` to run them.

## Files

| # | File | Topic |
|---|------|-------|
| 01 | `01_numpy_pandas_matplotlib_intro.py` | Basic NumPy functions, Pandas DataFrame filtering, bar chart and heatmap |
| 02 | `02_array_creation_and_properties.py` | zeros/ones, shape, ndim, size, dtype, student marks example |
| 03 | `03_array_creation_exercises.py` | Exercises on 1D/2D/3D arrays, np.eye, dtype |
| 04 | `04_indexing_slicing_boolean_fancy.py` | Indexing, slicing, boolean and fancy indexing (1D, 2D, 3D) |
| 05 | `05_student_dataset_indexing.py` | Student dataset: selecting rows and columns, conditions |
| 06 | `06_indexing_assignments.py` | Indexing assignments, with a 10-student dataset |
| 07 | `07_reshape_transpose_broadcasting_notes.py` | Notes: reshape, flatten vs ravel, transpose, resize, broadcasting |
| 08 | `08_reshape_broadcasting_questions.py` | Practice questions: reshape, bonus marks, subtracting the column mean |
| 09 | `09_reshape_broadcasting_tasks.py` | Tasks: reshape to 3D, transpose, resize, 3D broadcasting |
| 10 | `10_student_analysis_stepwise.py` | Step-by-step student analysis: totals, topper, pass/fail, normalization |
| 11 | `11_student_performance_report.py` | Full student performance report, including ranking |
| 12 | `12_math_stats_linear_algebra_notes.py` | Notes: arithmetic, mean/var/std, dot product, matrix multiply, determinant, inverse |
| 13 | `13_marks_analysis_mini_project.py` | Mini project: marks analysis per student and per subject |
| 14 | `14_mse_rmse.py` | MSE and RMSE calculation |
| 15 | `15_math_stats_practice_tasks.py` | Practice tasks on statistics, dot product, matrix ops, MSE/RMSE |

## Topics covered

- Array creation and properties
- Indexing and slicing
- Reshaping and broadcasting
- Statistics
- Linear algebra
- Error metrics (MSE, RMSE)
