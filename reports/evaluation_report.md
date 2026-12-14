# Model Evaluation Report

Dataset: UCI Student Performance (Mathematics: student-mat.csv)
Rows used: 395 | Train: 316 | Test: 79
Target: Pass when G3 >= 10; otherwise Fail.

## Test-set metrics

| Metric | Dummy baseline | Logistic Regression |
|---|---:|---:|
| Accuracy | 0.6709 | 0.6456 |
| Balanced accuracy | 0.5000 | 0.5693 |
| Precision (Pass) | 0.6709 | 0.7119 |
| Recall (Pass) | 1.0000 | 0.7925 |
| F1 (Pass) | 0.8030 | 0.7500 |
| ROC-AUC | 0.5000 | 0.5769 |

## Confusion matrix
Rows = actual [Fail, Pass]; columns = predicted [Fail, Pass].

[[9, 17], [11, 42]]

## Method
Stratified 80/20 split (random_state=42). Preprocessing is inside a Pipeline and fitted on training data only.
G1 and G2 are excluded to avoid using prior period grades that UCI documents as strongly correlated with G3.

## Limitations
- Dataset represents students from two Portuguese schools and may not generalize elsewhere.
- This is a classroom demonstration, not a validated real-world intervention tool.
- A held-out test score does not prove causality or guarantee an individual outcome.
