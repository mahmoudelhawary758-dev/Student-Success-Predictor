# User Guide

## Assess a student

1. Open the StudentSuccess home page.
2. Enter the student's age (15–22).
3. Select weekly study time using the dataset's four categories.
4. Enter past class failures (0–3).
5. Enter recorded school absences (0–93).
6. Select whether family educational support is available (Yes/No).
7. Select whether the student has internet access at home (Yes/No).
8. Select **Generate prediction**.

## Understand the result

The result page shows the predicted class (Pass or Fail), the model's estimated probability for the Pass class, and the submitted indicators. The probability is a model output, not a guarantee, and should not be interpreted as a student's definitive future outcome.

A result of **May Need Support** is a prompt to review the student's circumstances and consider supportive interventions. It is not a label to use for punishment, exclusion, or a high-stakes decision.

## If an error appears

- Check that every field has a value.
- Use whole numbers for age, study time category, failures, and absences.
- Keep numeric values within the ranges shown under each field.
- Choose Yes or No for family support and internet access.
- If the service says the model is not ready, the administrator must train or restore `student_model.pkl`.

## Responsible use

This is an educational prototype trained on historical records from two Portuguese schools. It has not been validated for real-world student intervention or for other countries/school systems. Use human review and local evidence; do not use the prediction as the sole basis for academic decisions.
