from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import confusion_matrix

# wczytanie danych
data = load_iris()

X = data.data
y = data.target


X_train, X_temp, y_train, y_temp = train_test_split(
    X, y, test_size=0.4, random_state=42
)

X_val, X_test, y_val, y_test = train_test_split(
    X_temp, y_temp, test_size=0.5, random_state=42
)

#k = 3
knn3 = KNeighborsClassifier(n_neighbors=3)

knn3.fit(X_train, y_train)

y_pred3 = knn3.predict(X_val)

cm3 = confusion_matrix(y_val, y_pred3)

print(cm3)

#k = 5
knn5 = KNeighborsClassifier(n_neighbors=5)

knn5.fit(X_train, y_train)

y_pred5 = knn5.predict(X_val)

cm5 = confusion_matrix(y_val, y_pred5)

print(cm5)
