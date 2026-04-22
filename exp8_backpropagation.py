import numpy as np
from sklearn.neural_network import MLPClassifier

# 1. Create non-linear XOR data
X = np.array([[0, 0], [0, 1], [1, 0], [1, 1]])
y = np.array([0, 1, 1, 0])

# 2. Create Multi-Layer Perceptron
model = MLPClassifier(hidden_layer_sizes=(2,), max_iter=1000)

# 3. Train model
model.fit(X, y)

# 4. Predict
predictions = model.predict(X)
print("Predictions:", predictions)
