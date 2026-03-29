from sklearn.cluster import KMeans
import numpy as np

def kmeans():
    X = np.array([[1,2],[1,4],[3,2],[5,8],[6,9]])
    model = KMeans(n_clusters=2)
    model.fit(X)

    print("Labels:", model.labels_)
    print("Centroids:", model.cluster_centers_)

kmeans()