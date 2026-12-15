# Ocena klasyfikatora KNN: macierz pomyłek

Projekt pokazuje, jak sprawdzić, **jak dobrze działa model klasyfikacji**.
Klasyfikator KNN jest testowany dla różnych wartości k, a jego wyniki są
oceniane za pomocą **macierzy pomyłek** (confusion matrix) i miar jakości:
Accuracy, Precision i Recall.

Zadanie jest zrobione na dwa sposoby:

- **ręcznie w Excelu**: na własnym zbiorze danych, dla k = 3, 4, 5, 7 i 9,
- **w Pythonie**: na zbiorze **Iris** z biblioteki scikit-learn, dla k = 3 i 5.

Projekt powstał w ramach nauki podstaw uczenia maszynowego.

## Pliki

| Plik                         | Zawartość                                              |
|------------------------------|--------------------------------------------------------|
| `confusion_matrix_excel.xlsx`| ręczne macierze pomyłek i miary jakości w Excelu       |
| `main.py`                    | macierze pomyłek w Pythonie (zbiór Iris, scikit-learn) |

## Podstawowe pojęcia

### Podział danych

Dane dzielone są na trzy części:

| Zbiór          | Do czego służy                                              |
|----------------|-------------------------------------------------------------|
| uczący (train) | model uczy się na tych danych                               |
| walidacyjny    | porównujemy różne ustawienia modelu (np. różne k)           |
| testowy        | ostateczne sprawdzenie wybranego modelu na nowych danych    |

### Macierz pomyłek

Tabela, która pokazuje, ile punktów z każdej prawdziwej grupy model
przypisał do każdej grupy. Wiersze to **prawdziwe** grupy, kolumny to grupy
**przewidziane** przez model. Liczby na przekątnej to poprawne odpowiedzi,
a wszystko poza przekątną to błędy.

Przy ocenie jednej klasy (tu: grupy A, traktowanej jako „pozytywna”)
wyróżnia się:

- **TP** (True Positive): punkt z A poprawnie rozpoznany jako A,
- **FN** (False Negative): punkt z A błędnie przypisany do innej grupy,
- **FP** (False Positive): punkt z innej grupy błędnie przypisany do A,
- **TN** (True Negative): punkt spoza A poprawnie nie przypisany do A.

### Miary jakości

| Miara         | Wzór                          | Co mówi                                                   |
|---------------|-------------------------------|-----------------------------------------------------------|
| **Accuracy**  | (TP + TN) / wszystkie         | jaka część wszystkich odpowiedzi modelu jest poprawna     |
| **Precision** | TP / (TP + FP)                | ile z punktów oznaczonych jako A naprawdę należy do A     |
| **Recall**    | TP / (TP + FN)                | jaką część wszystkich punktów z A model znalazł           |

## Wersja w Excelu

Dane mają 2 cechy (`Income`, `Expenses`) i 3 grupy (A, B, C):

- zbiór uczący: 40 punktów,
- zbiór walidacyjny: 10 punktów,
- zbiór testowy: 10 punktów.

### Wybór k na zbiorze walidacyjnym

Dla każdej wartości k arkusz zawiera przewidywania, macierz pomyłek
i miary jakości dla grupy A:

| k | Accuracy | Precision (A) | Recall (A) |
|---|----------|---------------|------------|
| 3 | 0,80     | 0,67          | 0,67       |
| 4 | 0,90     | 1,00          | 0,67       |
| 5 | 0,90     | 0,75          | 1,00       |
| 7 | 0,90     | 1,00          | 0,67       |
| 9 | 0,90     | 1,00          | 0,67       |

Wnioski:
- model z **k = 3** popełnia najwięcej błędów (najniższe Accuracy),
- model z **k = 5** znajduje wszystkie punkty z grupy A (Recall = 1).

### Sprawdzenie na zbiorze testowym

Model z k = 5 sprawdzono na zbiorze testowym:

|            | Pred A | Pred B | Pred C |
|------------|--------|--------|--------|
| **True A** | 3      | 0      | 0      |
| **True B** | 1      | 3      | 0      |
| **True C** | 0      | 0      | 3      |

- Accuracy: **0,90**
- Precision (A): **0,75**
- Recall (A): **1,00**

Model pomylił się tylko raz: jeden punkt z grupy B przypisał do grupy A.

## Wersja w Pythonie

Program korzysta z wbudowanego w scikit-learn zbioru **Iris**: 150 kwiatów
irysa z 3 gatunków, opisanych 4 pomiarami (długość i szerokość płatka
oraz działki kielicha).

1. Dane są dzielone na zbiór uczący (60%), walidacyjny (20%) i testowy (20%)
   funkcją `train_test_split`.
2. Model KNN jest trenowany dla k = 3 i k = 5.
3. Dla każdego modelu liczona jest macierz pomyłek na zbiorze walidacyjnym
   (`confusion_matrix`).

### Wymagania

- Python 3
- biblioteka `scikit-learn`

```bash
pip install scikit-learn
```

Zbiór Iris jest wbudowany w bibliotekę, więc nie trzeba pobierać żadnych
plików z danymi.

### Uruchomienie

```bash
python main.py
```

### Wynik

```
[[12  0  0]
 [ 0  6  0]
 [ 0  0 12]]
[[12  0  0]
 [ 0  6  0]
 [ 0  0 12]]
```

Pierwsza macierz to model z k = 3, druga z k = 5. Wszystkie wartości leżą
na przekątnej, czyli oba modele poprawnie sklasyfikowały wszystkie 30
kwiatów ze zbioru walidacyjnego (Accuracy = 1,00). Gatunki irysów są łatwe
do rozróżnienia, dlatego wybór k nie zmienia tu wyniku.

## Czego się nauczyłam

- jak dzielić dane na zbiór uczący, walidacyjny i testowy,
- jak budować i odczytywać macierz pomyłek,
- czym są TP, FP, FN i TN,
- jak liczyć Accuracy, Precision i Recall oraz co oznacza każda z nich,
- jak dobierać parametr k, porównując wyniki na zbiorze walidacyjnym,
- jak korzystać z gotowych zbiorów danych i metryk w scikit-learn.
