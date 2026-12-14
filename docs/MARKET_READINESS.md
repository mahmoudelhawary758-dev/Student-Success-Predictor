# Market Readiness

## Value proposition

StudentSuccess turns a small set of student indicators into an easy-to-read early-warning estimate. Its proposed value is to help educators start a supportive review sooner, rather than manually combining several indicators. The tool is designed as a decision-support prototype; it does not replace teachers, counselors, or institutional policy.

## Alternatives and competitor landscape

| Alternative | What it offers | StudentSuccess positioning / trade-off |
|---|---|---|
| Manual spreadsheets and periodic reports | Familiar, low-cost tracking and educator control | StudentSuccess automates one narrowly defined estimate, but uses fewer contextual factors and should complement—not replace—manual review. |
| Learning Management System (LMS) analytics | Engagement and course activity reporting within an institution's learning platform | StudentSuccess is a small standalone prototype focused on six indicators; it does not integrate with an LMS or provide its breadth of activity data. |
| Dedicated student-success / education analytics platforms | Broader dashboards, institutional integrations, cohort monitoring, and intervention workflows (depending on vendor) | StudentSuccess is simpler and easier to demonstrate, but is much less comprehensive and has not been validated for operational use. |

This is a category-level comparison of alternatives, not a claim that StudentSuccess outperforms named commercial products. A real procurement comparison would require selecting vendors and testing the same requirements, costs, privacy terms, and datasets.

## Sustainability / business idea

A possible future model is a school- or university-level subscription with a dashboard for authorized staff, cohort-level monitoring, and human-reviewed support workflows. A responsible pilot would require institutional approval, data-protection review, local validation, staff training, and a clear process for students to question or correct data. The current project does not implement accounts, billing, institution integrations, or a production dashboard.

## Limitations and risks

- The dataset contains 395 Mathematics records from two Portuguese schools; it may not represent other countries, age groups, curricula, or current cohorts.
- The held-out test accuracy recorded in this project is 64.56%; accuracy alone does not establish usefulness or fairness.
- The target is derived from final grade `G3`, and the selected inputs are limited to six fields.
- The model may miss important context such as health, teaching quality, socioeconomic circumstances, language, or changes during the school year.
- The estimated Pass probability is not a guarantee and has not been demonstrated to be calibrated for a new population.
- The app is a classroom prototype, not a validated intervention or high-stakes decision system.
- Student information is sensitive. A real deployment would need access control, secure storage, retention rules, consent/legal review, and privacy safeguards; those features are not implemented in this prototype.

## Responsible next steps before real use

1. Validate on a recent, representative, locally approved dataset.
2. Evaluate per-class precision/recall, calibration, subgroup performance, and false-negative/false-positive impacts.
3. Run a supervised pilot where educators review predictions and document whether interventions help.
4. Add authentication, role-based access, audit logs, privacy controls, and secure data handling.
5. Reassess model performance regularly and provide a way to challenge incorrect records or outcomes.
