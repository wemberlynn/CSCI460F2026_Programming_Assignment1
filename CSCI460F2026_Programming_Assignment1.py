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
