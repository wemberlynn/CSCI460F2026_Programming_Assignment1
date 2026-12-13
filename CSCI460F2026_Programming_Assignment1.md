---
title: Naive Bayes Report
author: Emberlynn McKinney
date: 2026-10-25
classoption: onecolumn
geometry: margin=1in
header-includes: |
    \usepackage{amsmath}
    \usepackage{setspace}
    \newcommand{\Pb}[1]{\text{Pr}\{#1\}}
...

```text
######################################################
#  Student Name: Emberlynn McKinney
#  Course Code: CSCI 460 -- Fall 2026
#  Assignment Due Date: 2026-10-25
#  GitHub Link: https://github.com/wemberlynn/CSCI460F2026_Programming_Assignment1
######################################################
```

## Section I: Experimental Design and Explanation of Code

\setstretch{1.5}

Data on bank marketing was downloaded from the UC Irvine Machine Learning
repository, which can be found at:

> [https://archive.ics.uci.edu/](https://archive.ics.uci.edu/)

To prepare the data, it was read from its semicolon-separated file into a
Pandas data frame, and string-value fields were automatically assigned integer
values based on the order of first occurence of each unique value, except for
the output $y$ (class) column, which was assigned $1$ to `"yes"` and $0$ to
`"no"`, so that predictions could be easily interpreted.

The data was then split, stratified based on the value of the $y$ (class)
column. For task II, there were 10 iterations, each randomly splitting the data
70% training--30% testing. For task III, there were 9 iterations of 10 inner
iterations each, with the split of the data being $10\%\:\times$ the outer
iteration number for training and the complement of the training for testing.

A Gaussian Naive Bayes model was constructed and fit to the freshly split data
for each iteration, and then the reserved data was predicted on, and accuracy
and F1 scores calculated. The full accuracy and F1 scores can be seen in
Appendix A. Means and standard deviations were calculated for Task II and each
outer iteration of Task III, and then the mean and standard deviation of the
means for each outer iteration were calculated to ascertain if the difference
in split proportions were having any effect on accuracy and F1 score. The means
for Task III can be seen on the following page in Table 1.

The full code is available in Appendix B and at:

> [https://github.com/wemberlynn/CSCI460F2026_Programming_Assignment1][GH]

[GH]: https://github.com/wemberlynn/CSCI460F2026_Programming_Assignment1

\setstretch{1.0} \newpage

## Section II: Observations on Results

   Iteration    Accuracy          F1   Testing %
  ----------  ----------  ----------  ----------
           1    0.844126    0.834180         90%
           2    0.845876    0.835768         80%
           3    0.844553    0.834508         70%
           4    0.844804    0.834911         60%
           5    0.846266    0.836948         50%
           6    0.844247    0.834598         40%
           7    0.845193    0.835415         30%
           8    0.844056    0.833880         20%
           9    0.844029    0.833739         10%
        mean    0.844795    0.834883         N/A
       stdev    0.000824    0.001022         N/A

\setstretch{1.5} \vspace{-5ex}

**Table 1. Mean Accuracy and F1 Score of Each Iteration in Task III.** The
standard deviation for mean accuracy and F1 Score between different splits of
the data is very small, indicating that for this problem, the training-testing
split, at least when a minimum of 10% of the data went to one or the other, has
little impact on the results. This does not mean that the split would not have
a greater impact for other problems, but the Gaussian Naive Bayes model seems
to produce roughly the same accuracy regardless of split within reason. The
only observation I can really make here is that the 50%-50% split happened on
this run to be the highest, and with many iterations perhaps that would bear
out as the best split.

\setstretch{0.95}

## Appendix A: Result Tables

```text
Task II Results
   Iteration    Accuracy          F1
           1    0.849823    0.839936
           2    0.842451    0.831190
           3    0.842746    0.831669
           4    0.843704    0.834028
           5    0.841861    0.831027
           6    0.845400    0.835614
           7    0.847759    0.838575
           8    0.848570    0.840054
           9    0.844810    0.835390
          10    0.847906    0.837811
        mean    0.845503    0.835529
       stdev    0.002845    0.003507
Task III Results - Iteration 1 (Training-Testing: 10%-90%)
   Iteration    Accuracy          F1
           1    0.834431    0.822576
           2    0.839617    0.828641
           3    0.849865    0.841836
           4    0.841140    0.830885
           5    0.848341    0.836341
           6    0.850528    0.841440
           7    0.846670    0.836842
           8    0.846129    0.836768
           9    0.840477    0.830193
          10    0.844065    0.836275
        mean    0.844126    0.834180
       stdev    0.005150    0.006021
```

\newpage

```text
Task III Results - Iteration 2 (Training-Testing: 20%-80%)
   Iteration    Accuracy          F1
           1    0.842185    0.830442
           2    0.860599    0.853142
           3    0.845033    0.835278
           4    0.837762    0.826580
           5    0.845697    0.836479
           6    0.847107    0.838043
           7    0.838674    0.827785
           8    0.849457    0.840421
           9    0.844535    0.832884
          10    0.847715    0.836625
        mean    0.845876    0.835768
       stdev    0.006398    0.007565
Task III Results - Iteration 3 (Training-Testing: 30%-70%)
   Iteration    Accuracy          F1
           1    0.846183    0.836274
           2    0.844066    0.833368
           3    0.847415    0.837916
           4    0.847036    0.838166
           5    0.839832    0.829346
           6    0.847921    0.838562
           7    0.846341    0.835397
           8    0.840148    0.829290
           9    0.842960    0.832782
          10    0.843624    0.833975
        mean    0.844553    0.834508
       stdev    0.002923    0.003396
Task III Results - Iteration 4 (Training-Testing: 40%-60%)
   Iteration    Accuracy          F1
           1    0.844030    0.833793
           2    0.844325    0.835026
           3    0.843735    0.834123
           4    0.839385    0.828020
           5    0.845025    0.836010
           6    0.849854    0.841503
           7    0.849523    0.839721
           8    0.848011    0.838049
           9    0.839385    0.828244
          10    0.844767    0.834621
        mean    0.844804    0.834911
       stdev    0.003633    0.004366
Task III Results - Iteration 5 (Training-Testing: 50%-50%)
   Iteration    Accuracy          F1
           1    0.841591    0.831179
           2    0.847828    0.838760
           3    0.831815    0.818772
           4    0.851013    0.842595
           5    0.852207    0.844210
           6    0.845041    0.835693
           7    0.847740    0.839708
           8    0.849686    0.841071
           9    0.853092    0.844732
          10    0.842652    0.832757
        mean    0.846266    0.836948
       stdev    0.006377    0.007859
```

\newpage

```text
Task III Results - Iteration 6 (Training-Testing: 60%-40%)
   Iteration    Accuracy          F1
           1    0.837490    0.826648
           2    0.848161    0.838874
           3    0.850594    0.842905
           4    0.842577    0.831948
           5    0.844346    0.834684
           6    0.847387    0.838725
           7    0.842521    0.831816
           8    0.840807    0.830948
           9    0.844733    0.835631
          10    0.843848    0.833801
        mean    0.844247    0.834598
       stdev    0.003788    0.004682
Task III Results - Iteration 7 (Training-Testing: 70%-30%)
   Iteration    Accuracy          F1
           1    0.849307    0.840891
           2    0.845916    0.836008
           3    0.849454    0.840758
           4    0.846653    0.836961
           5    0.850413    0.841786
           6    0.837659    0.826897
           7    0.841861    0.830100
           8    0.844736    0.835384
           9    0.846874    0.836986
          10    0.839059    0.828377
        mean    0.845193    0.835415
       stdev    0.004391    0.005320
Task III Results - Iteration 8 (Training-Testing: 80%-20%)
   Iteration    Accuracy          F1
           1    0.844078    0.834281
           2    0.844410    0.834484
           3    0.839213    0.827363
           4    0.841535    0.830615
           5    0.853257    0.844342
           6    0.842641    0.832862
           7    0.843415    0.834324
           8    0.845737    0.835230
           9    0.840097    0.829227
          10    0.846179    0.836073
        mean    0.844056    0.833880
       stdev    0.003944    0.004626
Task III Results - Iteration 9 (Training-Testing: 90%-10%)
   Iteration    Accuracy          F1
           1    0.847634    0.836796
           2    0.842990    0.830907
           3    0.841221    0.831597
           4    0.842548    0.831307
           5    0.852278    0.843575
           6    0.840336    0.830930
           7    0.842990    0.832951
           8    0.840557    0.829633
           9    0.844759    0.834919
          10    0.844980    0.834774
        mean    0.844029    0.833739
       stdev    0.003658    0.004116
```

\newpage

```text
Task III Metatable
   Iteration    Accuracy          F1
           1    0.844126    0.834180
           2    0.845876    0.835768
           3    0.844553    0.834508
           4    0.844804    0.834911
           5    0.846266    0.836948
           6    0.844247    0.834598
           7    0.845193    0.835415
           8    0.844056    0.833880
           9    0.844029    0.833739
        mean    0.844795    0.834883
       stdev    0.000824    0.001022
```

\setstretch{1.0}

## Appendix B: Code

```python
#!/usr/bin/env python3
######################################################
#  Student Name: Emberlynn McKinney
#  Course Code: CSCI 460 -- Fall 2026
#  Assignment Due Date: 2026-10-25
#  GitHub Link: https://github.com/wemberlynn/CSCI460F2026_Programming_Assignment1
######################################################

# Standard library imports.
import os
import statistics

# Required libraries: NumPy, Pandas, SKLearn.
import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.naive_bayes import GaussianNB

# Import performance metric libraries (code from assignment).
from sklearn.metrics import (
        accuracy_score,
        confusion_matrix,
        ConfusionMatrixDisplay,
        f1_score,
        classification_report)

def print_performance(y_pred, y_test):
    # Measure the performance (code from assignment).
    accuracy = accuracy_score(y_pred, y_test)
    f1 = f1_score(y_pred, y_test, average="weighted")
    #print("The accuracy of my Naive Bayes Model is:", accuracy)
    #print("The F1 Score of my Naive Bayes Model is:", f1)
    # Return the performance values to be included in tables.
    return (accuracy, f1)
```

\newpage

```python
def enumerate_column(df, name):
    # Create a mapping to integers based on the first appearance in the dataset
    # of each value.
    mapping = {}
    for i, value in enumerate(df[name].unique()):
        mapping[value] = i
    # Apply the mapping.
    df[name] = df[name].map(mapping)

def train_and_predict(X, y, test_size=0.3):
    # Split the test data (70-30 by default), stratified.
    X_train, X_test, y_train, y_test = train_test_split(X, y,
                                                        test_size=test_size,
                                                        stratify=y)
    #print(f"Training-Testing: {len(y_train)}-{len(y_test)}")
    # Train the model on the training dataset.
    nb = GaussianNB()
    nb.fit(X_train, y_train)
    # Predict for the testing dataset.
    y_pred = nb.predict(X_test)
    # Evaluate performance of the model.
    return print_performance(y_pred, y_test)

def print_task_results(performance):
    # Print results table.
    print("   Iteration    Accuracy          F1")
    for i, (accuracy, f1) in enumerate(performance):
        print(f"  {i+1:>10d}  {accuracy:>10f}  {f1:>10f}")
    # Print mean row.
    acc_mean = statistics.mean([a for a, f in performance])
    f1_mean = statistics.mean([f for a, f in performance])
    print(f"        mean  {acc_mean:>10f}  {f1_mean:>10f}")
    # Print stdev row.
    acc_stdev = statistics.stdev([a for a, f in performance])
    f1_stdev = statistics.stdev([f for a, f in performance])
    print(f"       stdev  {acc_stdev:>10f}  {f1_stdev:>10f}")
    return (acc_mean, f1_mean)
```

\newpage

```python
def main():
    # Read the CSV file bank-full.csv in the script directory into a Pandas
    # data frame.
    csv_filename = os.path.join(os.path.dirname(__file__), "bank-full.csv")
    csv_read = pd.read_csv = pd.read_csv(csv_filename, sep=";")
    df = pd.DataFrame(csv_read)
    # These are the columns that can be mapped based on first appearance of
    # each value in the dataset.
    enumerable_columns = ["job", "marital", "education", "default", "housing",
                          "loan", "contact", "month", "poutcome"]
    # Generate and apply mappings.
    for name in enumerable_columns:
        enumerate_column(df, name)
    # Hard-coded mapping for the class.
    y_mapping = {"yes": 1, "no": 0}
    df["y"] = df["y"].map(y_mapping)
    # Extract numpy arrays for input matrix and output vector.
    X = df.drop("y", axis=1).to_numpy()
    y = df["y"].to_numpy()
    # Task II
    performance2 = [train_and_predict(X, y) for x in range(10)]
    print("Task II Results")
    print_task_results(performance2)
    # Task III
    stats = []
    for iteration in range(1, 10):
        test_size = 1 - 0.1*iteration
        performance3 = [train_and_predict(X, y, test_size=test_size)
                        for x in range(10)]
        ptr, pte = 10*iteration, 100 - 10*iteration
        print(f"Task III Results - Iteration {iteration} "
              f"(Training-Testing: {ptr}%-{pte}%)")
        stats.append(print_task_results(performance3))
    print("Task III Metatable")
    print_task_results(stats)

# Boilerplate.
if __name__ == "__main__":
    main()
```
