"""Train and evaluate Student Success Predictor using the real UCI dataset."""
from pathlib import Path
import json
import joblib
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.dummy import DummyClassifier
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (accuracy_score, balanced_accuracy_score,
    precision_score, recall_score, f1_score, roc_auc_score,
    confusion_matrix, classification_report)
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from download_dataset import main as download_dataset

BASE = Path(__file__).resolve().parent
DATA_PATH = BASE / "data" / "student-mat.csv"
MODEL_PATH = BASE / "student_model.pkl"
REPORT_DIR = BASE / "reports"
REPORT_DIR.mkdir(exist_ok=True)
NUMERIC = ["age", "studytime", "failures", "absences"]
CATEGORICAL = ["famsup", "internet"]
FEATURES = NUMERIC + CATEGORICAL
TARGET = "pass"  # 1 when final grade G3 >= 10; otherwise 0


def evaluate(y_true, pred, proba):
    return {
        "accuracy": round(float(accuracy_score(y_true, pred)), 4),
        "balanced_accuracy": round(float(balanced_accuracy_score(y_true, pred)), 4),
        "precision_pass": round(float(precision_score(y_true, pred, zero_division=0)), 4),
        "recall_pass": round(float(recall_score(y_true, pred, zero_division=0)), 4),
        "f1_pass": round(float(f1_score(y_true, pred, zero_division=0)), 4),
        "roc_auc": round(float(roc_auc_score(y_true, proba)), 4),
        "confusion_matrix_labels": ["Fail", "Pass"],
        "confusion_matrix": confusion_matrix(y_true, pred, labels=[0, 1]).tolist(),
    }


def main():
    download_dataset()
    df = pd.read_csv(DATA_PATH, sep=";")
    required = FEATURES + ["G3"]
    missing = [c for c in required if c not in df.columns]
    if missing:
        raise ValueError(f"Dataset is missing required columns: {missing}")
    # Do not use G1/G2: UCI warns that they are strongly correlated with final grade G3.
    clean = df[required].copy()
    clean["G3"] = pd.to_numeric(clean["G3"], errors="coerce")
    clean = clean.dropna(subset=["G3"])
    clean[TARGET] = (clean["G3"] >= 10).astype(int)        
    X, y = clean[FEATURES], clean[TARGET]

    # Split first. All learned preprocessing is fitted inside the training pipeline only.
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.20, random_state=42, stratify=y
    )
    numeric_pipe = Pipeline([
        ("imputer", SimpleImputer(strategy="median"
        "")),
        ("scaler", StandardScaler()),
    ])
    categorical_pipe = Pipeline([
        ("imputer", SimpleImputer(strategy="most_frequent")),
        ("onehot", OneHotEncoder(handle_unknown="ignore")),
    ])
    preprocess = ColumnTransformer([
        ("numeric", numeric_pipe, NUMERIC),
        ("categorical", categorical_pipe, CATEGORICAL),
    ])
    model = Pipeline([
        ("preprocessing", preprocess),
        ("classifier", LogisticRegression(max_iter=2000, class_weight="balanced", random_state=42)),
    ])

    baseline = DummyClassifier(strategy="most_frequent")
    baseline.fit(X_train, y_train)
    base_pred = baseline.predict(X_test)
    base_prob = baseline.predict_proba(X_test)[:, 1]

    model.fit(X_train, y_train)
    pred = model.predict(X_test)
    prob = model.predict_proba(X_test)[:, 1]

    metrics = {
        "dataset": {
            "name": "UCI Student Performance (Mathematics: student-mat.csv)",
            "source": "Paulo Cortez (2008), UCI Machine Learning Repository, DOI: 10.24432/C5TG7T",
            "url": "https://archive.ics.uci.edu/dataset/320/student-performance",
            "rows_used": int(len(clean)), "features": FEATURES, "target": "Pass if G3 >= 10, Fail otherwise",
            "class_distribution": {"Fail": int((y == 0).sum()), "Pass": int((y == 1).sum())},
            "missing_values_in_selected_columns_before_imputation": int(clean[FEATURES].isna().sum().sum()),
        },
        "split": {"test_size": 0.20, "random_state": 42, "stratified": True,
                  "train_rows": int(len(X_train)), "test_rows": int(len(X_test))},
        "baseline_dummy_most_frequent": evaluate(y_test, base_pred, base_prob),
        "logistic_regression_pipeline": evaluate(y_test, pred, prob),
        "classification_report": classification_report(y_test, pred, target_names=["Fail", "Pass"], output_dict=True, zero_division=0),
        "preprocessing": ["Numeric median imputation", "StandardScaler for numeric features",
                          "Categorical most-frequent imputation", "OneHotEncoder(handle_unknown='ignore')"],
        "leakage_prevention": ["Train/test split before fitting preprocessing",
            "Imputers, scaler and encoder are fitted only on training rows inside Pipeline",
            "G1 and G2 excluded because UCI documents their strong correlation with final grade G3"],
        "limitations": ["Dataset represents students from two Portuguese schools and may not generalize elsewhere.",
            "This is a classroom demonstration, not a validated real-world intervention tool.",
            "A held-out test score does not prove causality or guarantee an individual outcome."],
    }
    joblib.dump(model, MODEL_PATH)
    (REPORT_DIR / "model_metrics.json").write_text(json.dumps(metrics, indent=2), encoding="utf-8")
    lines = ["# Model Evaluation Report", "", f"Dataset: {metrics['dataset']['name']}",
             f"Rows used: {len(clean)} | Train: {len(X_train)} | Test: {len(X_test)}",
             "Target: Pass when G3 >= 10; otherwise Fail.", "",
             "## Test-set metrics", "", "| Metric | Dummy baseline | Logistic Regression |", "|---|---:|---:|"]
    for key, label in [("accuracy","Accuracy"),("balanced_accuracy","Balanced accuracy"),("precision_pass","Precision (Pass)"),("recall_pass","Recall (Pass)"),("f1_pass","F1 (Pass)"),("roc_auc","ROC-AUC")]:
        lines.append(f"| {label} | {metrics['baseline_dummy_most_frequent'][key]:.4f} | {metrics['logistic_regression_pipeline'][key]:.4f} |")
    lines += ["", "## Confusion matrix", "Rows = actual [Fail, Pass]; columns = predicted [Fail, Pass].", "",
              str(metrics['logistic_regression_pipeline']['confusion_matrix']), "",
              "## Method", "Stratified 80/20 split (random_state=42). Preprocessing is inside a Pipeline and fitted on training data only.",
              "G1 and G2 are excluded to avoid using prior period grades that UCI documents as strongly correlated with G3.",
              "", "## Limitations", *[f"- {x}" for x in metrics['limitations']], ""]
    (REPORT_DIR / "evaluation_report.md").write_text("\n".join(lines), encoding="utf-8")
    print("\nTraining and evaluation complete.")
    print("Baseline:", metrics["baseline_dummy_most_frequent"])
    print("Logistic Regression:", metrics["logistic_regression_pipeline"])
    print(f"Saved model: {MODEL_PATH}")
    print(f"Saved reports: {REPORT_DIR}")

if __name__ == "__main__":
    main()
