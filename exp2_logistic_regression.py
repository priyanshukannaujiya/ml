import numpy as np
from sklearn.linear_model import LogisticRegression

# 1. Create study data
X = np.array([[1], [2], [4], [5], [6]]) 
y = np.array([0, 0, 1, 1, 1])

# 2. Create and train model
model = LogisticRegression()
model.fit(X, y)

# 3. Predict new value
prediction = model.predict([[3]])
print("Will pass?:", prediction)
