import numpy as np
from sklearn.linear_model import LinearRegression

# 1. Create data
X = np.array([[1], [2], [3], [4], [5]])
y = np.array([2, 4, 5, 4, 5])

# 2. Create and train model
model = LinearRegression()
model.fit(X, y)

# 3. Predict output for a new value
prediction = model.predict([[6]])
print("Prediction:", prediction)
