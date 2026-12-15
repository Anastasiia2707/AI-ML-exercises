import pandas as pd
from sklearn.neighbors import KNeighborsClassifier

# Zbiór uczący: klienci z przypisaną grupą
df = pd.read_csv('knn_dataset_python.csv', sep=";")
X = df[['Income', 'Expenses', 'Savings']].values
y = df['Group']

# Model KNN z 3 najbliższymi sąsiadami
knn = KNeighborsClassifier(n_neighbors=3)
knn.fit(X, y)

# Nowi klienci, dla których szukamy grupy
df_search = pd.read_csv('knn_search_dataset_python.csv', sep=";")
X_search = df_search[['Income', 'Expenses', 'Savings']].values

y_pred = knn.predict(X_search)

for group in y_pred:
    print(group)
