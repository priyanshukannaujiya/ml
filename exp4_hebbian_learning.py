import numpy as np

# 1. Data for Logical AND gate
X = np.array([[1, 1], [1, -1], [-1, 1], [-1, -1]])
Y = np.array([1, -1, -1, -1])

# 2. Initialize weights and bias
w = np.array([0, 0])
b = 0

# 3. Train using Hebb's rule
for i in range(len(X)):
    w = w + X[i] * Y[i]
    b = b + Y[i]

print("Final Weights:", w)
