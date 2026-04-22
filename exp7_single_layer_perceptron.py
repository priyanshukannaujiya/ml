import numpy as np

# 1. Inputs, targets, weights
X = np.array([[0, 0], [0, 1], [1, 0], [1, 1]]) # OR gate data
y = np.array([0, 1, 1, 1])
w = np.array([0.0, 0.0])
learning_rate = 0.1

# 2. Train perceptron (10 epochs)
for epoch in range(10):
    for i in range(len(X)):
        
        prediction = 1 if np.dot(X[i], w) > 0 else 0
        error = y[i] - prediction
        
        w = w + learning_rate * error * X[i]

print("Trained Weights:", w)
