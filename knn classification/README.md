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
