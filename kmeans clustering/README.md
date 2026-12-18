# Polish version (English version below)

# Grupowanie danych algorytmem K-means

Projekt dzieli zbiór danych o kredytach na 3 grupy (klastry) za pomocą
algorytmu **K-means**. Zadanie jest zrobione na dwa sposoby:

- **ręcznie w Excelu**: każdy krok algorytmu policzony formułami,
- **w Pythonie**: z użyciem gotowej biblioteki **scikit-learn**.

Dzięki temu widać, co dokładnie dzieje się „w środku” algorytmu, a potem
można porównać wynik z gotową implementacją. Projekt powstał w ramach nauki
podstaw uczenia maszynowego.

## Pliki

| Plik                | Zawartość                                          |
|---------------------|----------------------------------------------------|
| `kmeans_excel.xlsx` | ręczne obliczenia K-means w Excelu, z wykresami    |
| `main.py`           | ten sam algorytm w Pythonie (scikit-learn)         |

## Na czym polega K-means

K-means to algorytm **uczenia nienadzorowanego**: dostaje dane bez żadnych
etykiet i sam szuka w nich grup podobnych punktów.

Działa w kilku krokach:
1. Losowo wybiera 3 punkty startowe, czyli **centroidy** (środki grup).
2. Przypisuje każdy punkt danych do najbliższego centroidu.
3. Przesuwa każdy centroid na środek (średnią) przypisanych do niego punktów.
4. Powtarza kroki 2 i 3, aż grupy przestaną się zmieniać albo skończy się
   limit iteracji.

## Dane

Zbiór zawiera 20 wniosków kredytowych. Każdy ma 3 cechy:

- `Applicant_Income`: dochód wnioskodawcy,
- `Coapplicant_Income`: dochód współkredytobiorcy,
- `Loan_Amount`: kwota kredytu.

Dane zostały przygotowane tak, żeby tworzyły trzy wyraźne poziomy wartości:

| Grupa   | Applicant_Income | Coapplicant_Income | Loan_Amount |
|---------|------------------|--------------------|-------------|
| Niska   | ok. 5 000   | ok. 2 000    | ok. 100 000       |
| Średnia | ok. 15 000  | ok. 5 000    | ok. 300 000       |
| Wysoka  | ok. 30 000  | ok. 10 000   | ok. 600 000       |

## Wersja w Excelu

Algorytm jest policzony ręcznie, iteracja po iteracji:

1. **Centroidy startowe**: wybrane z danych (punkty 2, 7 i 8) i opisane
   jako `Centroid_A`, `Centroid_B`, `Centroid_C`.
2. **Odległości**: dla każdego punktu liczona jest odległość euklidesowa
   od każdego centroidu:
   ```
   =((A31-B23)^2+(B31-C23)^2+(C31-D23)^2)^0.5
   ```
3. **Przypisanie do grupy**: punkt trafia do najbliższego centroidu:
   ```
   =IF(AND(D31<=E31, D31<=F31), "A", IF(E31<=F31, "B", "C"))
   ```
4. **Nowe centroidy**: średnia punktów w każdej grupie (`AVERAGE`).
5. Kroki 2–4 są powtórzone w kolejnych blokach arkusza, aż centroidy
   przestaną się zmieniać.

Przy każdej iteracji są wykresy punktowe, które pokazują, jak zmieniają się
grupy.

| Iteracja    | Centroid A             | Centroid B              | Centroid C              |
|-------------|------------------------|-------------------------|-------------------------|
| start       | 5200 / 2100 / 105000   | 14800 / 4800 / 290000   | 15500 / 5200 / 310000   |
| 1           | 5029 / 2014 / 100714   | 14925 / 4925 / 296250   | 25133 / 8389 / 502778   |
| 2           | 5029 / 2014 / 100714   | 15129 / 5029 / 301429   | 30000 / 10000 / 600000  |
| 3           | 5029 / 2014 / 100714   | 15129 / 5029 / 301429   | 30000 / 10000 / 600000  |

W trzeciej iteracji centroidy już się nie zmieniają, więc algorytm się
**zbiegł**: znalazł ostateczny podział na grupy.

## Wersja w Pythonie

### Ustawienia modelu

```python
KMeans(n_clusters=3, max_iter=3, init='random', n_init=1, random_state=42)
```

| Parametr          | Znaczenie                                                   |
|-------------------|-------------------------------------------------------------|
| `n_clusters=3`    | szukamy 3 grup                                              |
| `max_iter=3`      | algorytm wykona najwyżej 3 iteracje                         |
| `init='random'`   | centroidy startowe są wybierane losowo                      |
| `n_init=1`        | algorytm uruchamia się tylko raz (bez powtórek)             |
| `random_state=42` | stałe ziarno losowania, dzięki czemu wynik jest powtarzalny |

### Wymagania

- Python 3
- biblioteki `numpy` i `scikit-learn`

Instalacja bibliotek:

```bash
pip install numpy scikit-learn
```

### Uruchomienie

```bash
python main.py
```

### Wynik

Program wypisuje numer klastra dla każdego punktu i współrzędne centroidów.

```
Numer klastra dla każdego punktu danych:
Punkt 1 : [  5000   2000 100000] ma numer Klastra 1
Punkt 2 : [  5200   2100 105000] ma numer Klastra 1
...
Punkt 6 : [ 15000   5000 300000] ma numer Klastra 2
...
Punkt 11 : [ 30000  10000 600000] ma numer Klastra 3
...

Centroidy:
[[  5028.57142857   2014.28571429 100714.28571429]
 [ 15128.57142857   5028.57142857 301428.57142857]
 [ 30000.          10000.         600000.        ]]
```

Algorytm poprawnie rozpoznał trzy grupy: niską, średnią i wysoką. Centroidy
leżą mniej więcej w środku każdej z nich.

Numeracja klastrów może się różnić w zależności od wersji scikit-learn
(np. grupa „wysoka” może dostać numer 1), ale podział punktów na grupy
pozostaje taki sam.

## Porównanie Excel i Python

Obie wersje dały ten sam podział na trzy grupy i dokładnie te same
centroidy:

| Grupa | Applicant_Income | Coapplicant_Income | Loan_Amount |
|-------|------------------|--------------------|-------------|
| A / 1 | 5 028,57         | 2 014,29           | 100 714,29  |
| B / 2 | 15 128,57        | 5 028,57           | 301 428,57  |
| C / 3 | 30 000           | 10 000             | 600 000     |

To potwierdza, że ręczne obliczenia w Excelu są poprawne i działają tak
samo jak gotowa implementacja w scikit-learn.

## Czego się nauczyłam

- jak krok po kroku działa algorytm K-means, policzony ręcznie w Excelu,
- jak liczyć odległość euklidesową i przypisywać punkty formułą `IF`,
- jak importować i używać bibliotek `numpy` i `scikit-learn`,
- jak działa algorytm K-means i czym są centroidy,
- czym różni się uczenie nienadzorowane od nadzorowanego,
- jak parametry modelu (`n_clusters`, `max_iter`, `random_state`)
  wpływają na wynik,
- jak odczytać wynik grupowania (`labels_`, `cluster_centers_`).

# English version 

# Data Clustering with the K-means Algorithm

This project divides a dataset of loan applications into 3 groups (clusters)
using the **K-means** algorithm. The task is done in two ways:

- **manually in Excel**: every step of the algorithm calculated with formulas,
- **in Python**: using the ready-made **scikit-learn** library.

This makes it possible to see exactly what happens "inside" the algorithm
and then compare the result with a ready-made implementation. The project
was created while learning the basics of machine learning.

## Files

| File                | Contents                                           |
|---------------------|----------------------------------------------------|
| `kmeans_excel.xlsx` | manual K-means calculations in Excel, with charts  |
| `main.py`           | the same algorithm in Python (scikit-learn)        |

## How K-means works

K-means is an **unsupervised learning** algorithm: it receives data without
any labels and finds groups of similar points on its own.

It works in a few steps:
1. It randomly chooses 3 starting points, called **centroids** (group centres).
2. It assigns each data point to the nearest centroid.
3. It moves each centroid to the centre (mean) of the points assigned to it.
4. It repeats steps 2 and 3 until the groups stop changing or the iteration
   limit is reached.

## Data

The dataset contains 20 loan applications. Each one has 3 features:

- `Applicant_Income`: the applicant's income,
- `Coapplicant_Income`: the co-applicant's income,
- `Loan_Amount`: the loan amount.

The data was prepared so that it forms three clear levels of values:

| Group  | Applicant_Income | Coapplicant_Income | Loan_Amount  |
|--------|------------------|--------------------|--------------|
| Low    | approx. 5,000    | approx. 2,000      | approx. 100,000 |
| Medium | approx. 15,000   | approx. 5,000      | approx. 300,000 |
| High   | approx. 30,000   | approx. 10,000     | approx. 600,000 |

## Excel version

The algorithm is calculated manually, iteration by iteration:

1. **Starting centroids**: chosen from the data (points 2, 7 and 8) and labelled
   `Centroid_A`, `Centroid_B`, `Centroid_C`.
2. **Distances**: for each point, the Euclidean distance to each centroid
   is calculated:
   ```
   =((A31-B23)^2+(B31-C23)^2+(C31-D23)^2)^0.5
   ```
3. **Group assignment**: the point is assigned to the nearest centroid:
   ```
   =IF(AND(D31<=E31, D31<=F31), "A", IF(E31<=F31, "B", "C"))
   ```
4. **New centroids**: the mean of the points in each group (`AVERAGE`).
5. Steps 2–4 are repeated in the following blocks of the sheet until the
   centroids stop changing.

Each iteration has scatter charts that show how the groups change.

| Iteration | Centroid A             | Centroid B              | Centroid C              |
|-----------|------------------------|-------------------------|-------------------------|
| start     | 5200 / 2100 / 105000   | 14800 / 4800 / 290000   | 15500 / 5200 / 310000   |
| 1         | 5029 / 2014 / 100714   | 14925 / 4925 / 296250   | 25133 / 8389 / 502778   |
| 2         | 5029 / 2014 / 100714   | 15129 / 5029 / 301429   | 30000 / 10000 / 600000  |
| 3         | 5029 / 2014 / 100714   | 15129 / 5029 / 301429   | 30000 / 10000 / 600000  |

In the third iteration the centroids no longer change, so the algorithm has
**converged**: it has found the final division into groups.

## Python version

### Model settings

```python
KMeans(n_clusters=3, max_iter=3, init='random', n_init=1, random_state=42)
```

| Parameter         | Meaning                                                     |
|-------------------|-------------------------------------------------------------|
| `n_clusters=3`    | we are looking for 3 groups                                 |
| `max_iter=3`      | the algorithm runs at most 3 iterations                     |
| `init='random'`   | the starting centroids are chosen randomly                  |
| `n_init=1`        | the algorithm runs only once (no repeats)                   |
| `random_state=42` | a fixed random seed, so the result is reproducible          |

### Requirements

- Python 3
- the `numpy` and `scikit-learn` libraries

Installing the libraries:

```bash
pip install numpy scikit-learn
```

### How to run

```bash
python main.py
```

### Output

The program prints the cluster number for each point and the centroid
coordinates. The messages are in Polish.

```
Numer klastra dla każdego punktu danych:
Punkt 1 : [  5000   2000 100000] ma numer Klastra 1
Punkt 2 : [  5200   2100 105000] ma numer Klastra 1
...
Punkt 6 : [ 15000   5000 300000] ma numer Klastra 2
...
Punkt 11 : [ 30000  10000 600000] ma numer Klastra 3
...

Centroidy:
[[  5028.57142857   2014.28571429 100714.28571429]
 [ 15128.57142857   5028.57142857 301428.57142857]
 [ 30000.          10000.         600000.        ]]
```

The algorithm correctly recognised the three groups: low, medium and high.
The centroids lie roughly in the middle of each group.

The cluster numbering may differ depending on the scikit-learn version
(e.g. the "high" group may get number 1), but the division of points into
groups stays the same.

## Excel vs Python comparison

Both versions produced the same division into three groups and exactly
the same centroids:

| Group | Applicant_Income | Coapplicant_Income | Loan_Amount |
|-------|------------------|--------------------|-------------|
| A / 1 | 5,028.57         | 2,014.29           | 100,714.29  |
| B / 2 | 15,128.57        | 5,028.57           | 301,428.57  |
| C / 3 | 30,000           | 10,000             | 600,000     |

This confirms that the manual calculations in Excel are correct and work
the same way as the ready-made implementation in scikit-learn.

## What I learned

- how the K-means algorithm works step by step, calculated manually in Excel,
- how to calculate the Euclidean distance and assign points with the `IF` formula,
- how to import and use the `numpy` and `scikit-learn` libraries,
- what centroids are and how they move between iterations,
- how unsupervised learning differs from supervised learning,
- how model parameters (`n_clusters`, `max_iter`, `random_state`)
  affect the result,
- how to read the clustering result (`labels_`, `cluster_centers_`).
