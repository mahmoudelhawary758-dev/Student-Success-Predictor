# System Architecture

## Overview

StudentSuccess is a Flask web application backed by a saved scikit-learn Pipeline. A user submits six student indicators through the assessment form. Flask validates the values, creates a one-row pandas DataFrame in the model's expected feature order, and asks the trained pipeline for a class prediction and the estimated probability of the Pass class.

## Components

- **Presentation:** `templates/index.html`, `templates/result.html`, and `static/style.css` provide the responsive browser interface.
- **Application/backend:** `app.py` provides the HTML routes, input validation, error handling, health check, and JSON prediction API.
- **Model:** `student_model.pkl` contains the preprocessing and Logistic Regression pipeline.
- **Training:** `train_model.py` loads the UCI Mathematics dataset, splits the data, fits preprocessing on training data only, evaluates a baseline and Logistic Regression, and writes the model and reports.
- **Data:** `data/student-mat.csv` is the original UCI Mathematics dataset.

## Request flow

1. Browser requests `GET /` and receives the assessment form.
2. User submits the six fields to `POST /predict`.
3. Flask validates required values and allowed ranges/categories.
4. The saved pipeline predicts the class and Pass probability.
5. Flask renders the result page. Invalid values return the form with an error message; service errors return a clear message and are logged by the backend.

## API flow

A client sends JSON to `POST /api/predict`. The API applies the same validation and prediction functions as the browser form, then returns JSON. `GET /health` reports whether the model file is present.

## Model pipeline

- Numeric fields: median imputation followed by StandardScaler.
- Categorical fields: most-frequent imputation followed by OneHotEncoder with unknown-category handling.
- Classifier: Logistic Regression with balanced class weights.
- Target: Pass when final Mathematics grade `G3 >= 10`; otherwise Fail.
- Inputs: `age`, `studytime`, `failures`, `absences`, `famsup`, `internet`.

`G1` and `G2` are excluded from the features. Preprocessing is fitted inside a Pipeline after the stratified train/test split to avoid fitting transformations on held-out test data.

## Deployment

The app can run locally with Flask's development server for demonstration. For hosted deployment, use Gunicorn (configured by `Procfile` and `render.yaml`) or the included Dockerfile. The production server binds to `0.0.0.0` and reads the port from the hosting environment.
