import numpy as np
from sklearn.mixture import GaussianMixture
from sklearn.datasets import make_blobs

X, y = make_blobs(n_samples=300, centers=4, random_state=42)

gmm = GaussianMixture(n_components=4, random_state=42)
gmm.fit(X)

labels = gmm.predict(X)
print("Converged:", gmm.converged_)
print("Number of iterations:", gmm.n_iter_)
print("Means of clusters:\n", gmm.means_)