# Polish version (English version below)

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

# English version

# KNN Classifier Evaluation: Confusion Matrix

This project shows how to check **how well a classification model works**.
A KNN classifier is tested for different values of k, and its results are
evaluated with a **confusion matrix** and quality metrics:
Accuracy, Precision and Recall.

The task is done in two ways:

- **manually in Excel**: on my own dataset, for k = 3, 4, 5, 7 and 9,
- **in Python**: on the **Iris** dataset from the scikit-learn library, for k = 3 and 5.

The project was created while learning the basics of machine learning.

## Files

| File                          | Contents                                                |
|-------------------------------|---------------------------------------------------------|
| `confusion_matrix_excel.xlsx` | manual confusion matrices and quality metrics in Excel  |
| `main.py`                     | confusion matrices in Python (Iris dataset, scikit-learn) |

## Key concepts

### Data split

The data is divided into three parts:

| Set            | What it is used for                                          |
|----------------|--------------------------------------------------------------|
| training       | the model learns from this data                              |
| validation     | comparing different model settings (e.g. different k)        |
| test           | final check of the chosen model on new data                  |

### Confusion matrix

A table that shows how many points from each true class the model assigned
to each class. Rows are the **true** classes, columns are the classes
**predicted** by the model. Numbers on the diagonal are correct answers,
and everything outside the diagonal is an error.

When evaluating one class (here: class A, treated as "positive"),
we distinguish:

- **TP** (True Positive): a point from A correctly recognised as A,
- **FN** (False Negative): a point from A wrongly assigned to another class,
- **FP** (False Positive): a point from another class wrongly assigned to A,
- **TN** (True Negative): a point outside A correctly not assigned to A.

### Quality metrics

| Metric        | Formula                       | What it tells us                                          |
|---------------|-------------------------------|-----------------------------------------------------------|
| **Accuracy**  | (TP + TN) / all               | what share of all the model's answers is correct          |
| **Precision** | TP / (TP + FP)                | how many of the points labelled as A really belong to A   |
| **Recall**    | TP / (TP + FN)                | what share of all points from A the model found           |

## Excel version

The data has 2 features (`Income`, `Expenses`) and 3 classes (A, B, C):

- training set: 40 points,
- validation set: 10 points,
- test set: 10 points.

### Choosing k on the validation set

For each value of k, the spreadsheet contains the predictions, the confusion
matrix and the quality metrics for class A:

| k | Accuracy | Precision (A) | Recall (A) |
|---|----------|---------------|------------|
| 3 | 0.80     | 0.67          | 0.67       |
| 4 | 0.90     | 1.00          | 0.67       |
| 5 | 0.90     | 0.75          | 1.00       |
| 7 | 0.90     | 1.00          | 0.67       |
| 9 | 0.90     | 1.00          | 0.67       |

Conclusions:
- the model with **k = 3** makes the most errors (lowest Accuracy),
- the model with **k = 5** finds all points from class A (Recall = 1).

### Check on the test set

The model with k = 5 was checked on the test set:

|            | Pred A | Pred B | Pred C |
|------------|--------|--------|--------|
| **True A** | 3      | 0      | 0      |
| **True B** | 1      | 3      | 0      |
| **True C** | 0      | 0      | 3      |

- Accuracy: **0.90**
- Precision (A): **0.75**
- Recall (A): **1.00**

The model made only one mistake: it assigned one point from class B to class A.

## Python version

The program uses the **Iris** dataset built into scikit-learn: 150 iris
flowers of 3 species, described by 4 measurements (petal and sepal length
and width).

1. The data is split into a training set (60%), a validation set (20%) and
   a test set (20%) with the `train_test_split` function.
2. The KNN model is trained for k = 3 and k = 5.
3. For each model, the confusion matrix on the validation set is calculated
   (`confusion_matrix`).

### Requirements

- Python 3
- the `scikit-learn` library

```bash
pip install scikit-learn
```

The Iris dataset is built into the library, so no data files need to be
downloaded.

### How to run

```bash
python main.py
```

### Output

```
[[12  0  0]
 [ 0  6  0]
 [ 0  0 12]]
[[12  0  0]
 [ 0  6  0]
 [ 0  0 12]]
```

The first matrix is the model with k = 3, the second with k = 5. All values
are on the diagonal, which means both models correctly classified all 30
flowers from the validation set (Accuracy = 1.00). Iris species are easy to
distinguish, so the choice of k does not change the result here.

## What I learned

- how to split data into training, validation and test sets,
- how to build and read a confusion matrix,
- what TP, FP, FN and TN are,
- how to calculate Accuracy, Precision and Recall and what each of them means,
- how to choose the parameter k by comparing results on the validation set,
- how to use built-in datasets and metrics in scikit-learn.
