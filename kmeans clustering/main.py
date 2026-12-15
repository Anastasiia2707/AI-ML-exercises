import numpy as np
from sklearn.cluster import KMeans


data = np.array ([
  [5000, 2000, 100000],
  [5200, 2100, 105000],
  [4800, 1900, 95000],
  [5100, 2050, 102000],
  [4900, 1950, 98000],
  [15000, 5000, 300000],
  [15500, 5200, 310000],
  [14800, 4800, 290000],
  [15200, 5100, 305000],
  [14900, 4900, 295000],
  [30000, 10000, 600000],
  [31000, 10500, 620000],
  [29000, 9500, 580000],
  [30500, 10200, 610000],
  [29500, 9800, 590000],
  [5000, 2000, 100000],
  [15000, 5000, 300000],
  [30000, 10000, 600000],
  [5200, 2100, 105000],
  [15500, 5200, 310000]
])

kmeans = KMeans(n_clusters=3, max_iter=3, init='random', n_init=1, random_state=42)
kmeans.fit(data)

labels = kmeans.labels_
centers = kmeans.cluster_centers_

print("Numer klastra dla każdego punktu danych:")
for i in range(len(data)):
    print("Punkt", i+1, ":", data[i], "ma numer Klastra", labels[i] + 1)

print("\nCentroidy:")
print(centers)
