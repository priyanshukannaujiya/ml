import numpy as np
from sklearn.svm import SVC

# 1. Create data
X = np.array([[1, 2], [1, 4], [5, 6], [5, 8]])
y = np.array([0, 0, 1, 1])

# 2. Create and train SVM model
model = SVC(kernel='linear')
model.fit(X, y)

# 3. Predict new value
prediction = model.predict([[6, 6]])
print("Predicted class:", prediction)
