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
