import numpy as np

# 1. Define inputs, weights, threshold
inputs = np.array([1, 1])
weights = np.array([1, 1])
threshold = 2

# 2. Calculate sum
net_input = np.dot(inputs, weights)

# 3. Apply threshold function
if net_input >= threshold:
    output = 1
else:
    output = 0

print("Neuron Output:", output)
