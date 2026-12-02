# Mean Squared Error (MSE)

import numpy as np

actual = np.array([100, 200, 300, 400])
predicted = np.array([90, 210, 280, 420])

errors = actual - predicted
squared_errors = errors ** 2

mse = np.mean(squared_errors)

print("Errors:", errors)
print("Squared Errors:", squared_errors)
print("MSE:", mse)



rmse = np.sqrt(mse)
print("RMSE:", rmse)