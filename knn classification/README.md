# Polish version (English version below)

# Algorytm k najbliższych sąsiadów (KNN): klasyfikacja i predykcja

Projekt pokazuje działanie algorytmu **KNN (k-Nearest Neighbors)** na danych
finansowych klientów. Zadanie jest zrobione na dwa sposoby:

- **ręcznie w Excelu**: każdy krok algorytmu policzony formułami,
- **w Pythonie**: z użyciem biblioteki **scikit-learn**.

Projekt powstał w ramach nauki podstaw uczenia maszynowego.

## Pliki

| Plik                             | Zawartość                                          |
|----------------------------------|----------------------------------------------------|
| `knn_excel.xlsx`                 | ręczne obliczenia KNN w Excelu (2 arkusze)         |
| `main.py`                        | klasyfikacja KNN w Pythonie (scikit-learn)         |
| `knn_dataset_python.csv`         | zbiór uczący: klienci z przypisaną grupą           |
| `knn_search_dataset_python.csv`  | nowi klienci, dla których szukamy grupy            |

## Na czym polega KNN

KNN to algorytm **uczenia nadzorowanego**: uczy się na danych, które mają
już przypisane etykiety (tu: grupy A, B, C).

Żeby ocenić nowy punkt, algorytm:
1. liczy odległość nowego punktu od każdego punktu w zbiorze uczącym,
2. wybiera **k najbliższych sąsiadów** (w tym projekcie k = 3),
3. podejmuje decyzję na podstawie tych sąsiadów:
   - **klasyfikacja**: wybiera grupę, która najczęściej występuje wśród
     sąsiadów,
   - **predykcja (regresja)**: liczy średnią wartość u sąsiadów.

Odległość liczona jest wzorem euklidesowym, czyli tak jak długość odcinka
między dwoma punktami.

## Dane

Zbiór uczący zawiera 20 klientów. Każdy klient ma 3 cechy i przypisaną grupę:

- `Income`: dochód,
- `Expenses`: wydatki,
- `Savings`: oszczędności,
- `Group`: grupa klienta (A, B lub C).

## Wersja w Excelu

### Arkusz „Klasyfikacja”

Cel: przypisać grupę dwóm nowym klientom na podstawie wszystkich 3 cech.

1. Dla każdego klienta ze zbioru uczącego liczona jest odległość od nowego
   klienta:
   ```
   =((A2-$A$28)^2+(B2-$B$28)^2+(C2-$C$28)^2)^0.5
   ```
2. Dane są sortowane według odległości, od najmniejszej.
3. Z 3 najbliższych sąsiadów wybierana jest grupa.

| Nowy klient (Income / Expenses / Savings) | Przewidziana grupa |
|-------------------------------------------|--------------------|
| 150 / 70 / 25                             | A                  |
| 24 / 57 / 132,5                           | B                  |

Arkusz zawiera też wykresy, które pokazują położenie punktów.

### Arkusz „Predykcja”

Cel: przewidzieć **oszczędności** (`Savings`) nowego klienta na podstawie
dochodu i wydatków.

1. Odległość liczona jest tylko z 2 cech (`Income` i `Expenses`):
   ```
   =((A2-$A$26)^2+(B2-$B$26)^2)^0.5
   ```
2. Dane są sortowane według odległości.
3. Przewidywane oszczędności to średnia oszczędności 3 najbliższych sąsiadów
   (`AVERAGE`).

| Nowy klient (Income / Expenses) | Przewidziane Savings |
|---------------------------------|----------------------|
| 28,18 / 34                      | 88,82                |
| 120,22 / 100                    | 75,58                |

## Wersja w Pythonie

Program wczytuje zbiór uczący z pliku CSV, trenuje klasyfikator KNN
(`KNeighborsClassifier`, k = 3) i przewiduje grupy dla nowych klientów
z drugiego pliku CSV.

### Wymagania

- Python 3
- biblioteki `numpy`, `pandas` i `scikit-learn`

Instalacja bibliotek:

```bash
pip install numpy pandas scikit-learn
```

### Uruchomienie

Pliki CSV muszą leżeć w tym samym folderze co `main.py`.

```bash
python main.py
```

Program wypisuje przewidzianą grupę dla każdego nowego klienta:

| Income | Expenses | Savings | Przewidziana grupa |
|--------|----------|---------|--------------------|
| 140    | 40       | 120     | C                  |
| 25     | 12       | 100     | B                  |
| 160    | 160      | 41      | B                  |
| 23     | 12       | 123     | B                  |

```
C
B
B
B
```

## Porównanie Excel i Python

Excel i Python używają tego samego zbioru uczącego (20 klientów), ale
klasyfikują różnych nowych klientów. Gdy klientów z Excela przeliczyć
w scikit-learn, wyniki są dokładnie takie same jak ręczne obliczenia:

- klasyfikacja: grupy **A** i **B**,
- predykcja oszczędności: **88,82** i **75,58**.

To potwierdza, że obliczenia w Excelu są poprawne.

## Czego się nauczyłam

- jak działa algorytm KNN i czym jest „k najbliższych sąsiadów”,
- czym różni się klasyfikacja (przewidywanie grupy) od regresji
  (przewidywanie liczby),
- jak liczyć odległość euklidesową w Excelu i sortować dane według niej,
- jak wczytywać dane z plików CSV za pomocą `pandas`,
- jak trenować model i robić predykcje w `scikit-learn` (`fit`, `predict`).

# English version

# k-Nearest Neighbors (KNN): Classification and Prediction

This project shows how the **KNN (k-Nearest Neighbors)** algorithm works on
customers' financial data. The task is done in two ways:

- **manually in Excel**: every step of the algorithm calculated with formulas,
- **in Python**: using the **scikit-learn** library.

The project was created while learning the basics of machine learning.

## Files

| File                             | Contents                                           |
|----------------------------------|----------------------------------------------------|
| `knn_excel.xlsx`                 | manual KNN calculations in Excel (2 sheets)        |
| `main.py`                        | KNN classification in Python (scikit-learn)        |
| `knn_dataset_python.csv`         | training set: customers with an assigned group     |
| `knn_search_dataset_python.csv`  | new customers whose group we want to find          |

## How KNN works

KNN is a **supervised learning** algorithm: it learns from data that already
has labels assigned (here: groups A, B, C).

To evaluate a new point, the algorithm:
1. calculates the distance from the new point to every point in the training set,
2. chooses the **k nearest neighbours** (in this project k = 3),
3. makes a decision based on these neighbours:
   - **classification**: chooses the group that appears most often among
     the neighbours,
   - **prediction (regression)**: calculates the average value of the neighbours.

The distance is calculated with the Euclidean formula, which is the length
of the straight line between two points.

## Data

The training set contains 20 customers. Each customer has 3 features and an
assigned group:

- `Income`: income,
- `Expenses`: expenses,
- `Savings`: savings,
- `Group`: the customer's group (A, B or C).

## Excel version

### Sheet "Klasyfikacja" (Classification)

Goal: assign a group to two new customers based on all 3 features.

1. For each customer in the training set, the distance to the new customer
   is calculated:
   ```
   =((A2-$A$28)^2+(B2-$B$28)^2+(C2-$C$28)^2)^0.5
   ```
2. The data is sorted by distance, from the smallest.
3. The group is chosen from the 3 nearest neighbours.

| New customer (Income / Expenses / Savings) | Predicted group |
|--------------------------------------------|-----------------|
| 150 / 70 / 25                              | A               |
| 24 / 57 / 132.5                            | B               |

The sheet also contains charts that show where the points are located.

### Sheet "Predykcja" (Prediction)

Goal: predict the **savings** (`Savings`) of a new customer based on income
and expenses.

1. The distance is calculated from only 2 features (`Income` and `Expenses`):
   ```
   =((A2-$A$26)^2+(B2-$B$26)^2)^0.5
   ```
2. The data is sorted by distance.
3. The predicted savings are the average savings of the 3 nearest neighbours
   (`AVERAGE`).

| New customer (Income / Expenses) | Predicted Savings |
|----------------------------------|-------------------|
| 28.18 / 34                       | 88.82             |
| 120.22 / 100                     | 75.58             |

## Python version

The program loads the training set from a CSV file, trains a KNN classifier
(`KNeighborsClassifier`, k = 3) and predicts the groups of new customers
from the second CSV file.

### Requirements

- Python 3
- the `numpy`, `pandas` and `scikit-learn` libraries

Installing the libraries:

```bash
pip install numpy pandas scikit-learn
```

### How to run

The CSV files must be in the same folder as `main.py`.

```bash
python main.py
```

The program prints the predicted group for each new customer:

| Income | Expenses | Savings | Predicted group |
|--------|----------|---------|-----------------|
| 140    | 40       | 120     | C               |
| 25     | 12       | 100     | B               |
| 160    | 160      | 41      | B               |
| 23     | 12       | 123     | B               |

```
C
B
B
B
```

## Excel vs Python comparison

Excel and Python use the same training set (20 customers), but classify
different new customers. When the customers from Excel are recalculated
in scikit-learn, the results are exactly the same as the manual calculations:

- classification: groups **A** and **B**,
- savings prediction: **88.82** and **75.58**.

This confirms that the calculations in Excel are correct.

## What I learned

- how the KNN algorithm works and what "k nearest neighbours" means,
- how classification (predicting a group) differs from regression
  (predicting a number),
- how to calculate the Euclidean distance in Excel and sort data by it,
- how to load data from CSV files with `pandas`,
- how to train a model and make predictions in `scikit-learn` (`fit`, `predict`).
