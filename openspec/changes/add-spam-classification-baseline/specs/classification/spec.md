## ADDED Requirements
### Requirement: Baseline spam classification (SVM)
The system SHALL provide a baseline spam classification pipeline that trains a Linear SVM model on TF-IDF (or Count) features derived from the project dataset. The pipeline SHALL support stratified cross-validation and produce evaluation artifacts.

#### Scenario: Produce baseline artifacts
- **WHEN** the baseline pipeline is executed on the project dataset
- **THEN** it produces at minimum:
  - `models/svm_linear.joblib` (trained Linear SVM model)
  - `models/tfidf_vectorizer.joblib` (the fitted vectorizer)
  - `reports/baseline_report.md` (contains class distribution, cross-validation F1, precision, recall, confusion matrix)

#### Scenario: Logistic Regression baseline available for comparison
- **WHEN** the baseline pipeline is executed with Logistic Regression enabled
- **THEN** it also produces `models/logreg.joblib` and includes LogReg metrics in the report

## ADDED Requirements
### Requirement: Phase2 placeholders
The repository SHALL include placeholders for follow-up phases (Phase2) in the proposal to be filled later.

#### Scenario: Empty placeholders
- **WHEN** the change is created
- **THEN** `proposal.md` contains Phase2 entries that are intentionally left empty for future expansion
