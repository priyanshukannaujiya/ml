import numpy as np
from sklearn.decomposition import PCA

# 1. Create data with 3 features 
X = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]])

# 2. Create PCA model
pca = PCA(n_components=2)

# 3. Transform data
reduced_data = pca.fit_transform(X)

print("Original Shape:", X.shape)
print("Reduced Shape:", reduced_data.shape)
