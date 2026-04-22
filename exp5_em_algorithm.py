import numpy as np
from sklearn.mixture import GaussianMixture

# 1. Create random 2D data
X = np.array([[1, 2], [1, 4], [8, 8], [9, 8]])

# 2. Create EM model
em_model = GaussianMixture(n_components=2)

# 3. Train the model
em_model.fit(X)

# 4. Predict clusters
clusters = em_model.predict(X)
print("Assigned Clusters:", clusters)
