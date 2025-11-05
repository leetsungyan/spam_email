## ADDED Requirements
### Requirement: Logistic Regression hyperparameter tuning and evaluation pipeline
The system SHALL provide an automated tuning pipeline for Logistic Regression models used in spam classification. The pipeline SHALL support TF-IDF or Count vectorization, grid search over regularization parameters, and stratified cross-validation.

#### Scenario: Run tuning and produce artifacts
- **WHEN** the tuning pipeline is executed with the project dataset
- **THEN** the pipeline produces:
  - a best-trained model artifact `models/logreg_tuned.joblib`
  - a saved vectorizer `models/tfidf_vectorizer.joblib` (or equivalent)
  - a report `reports/tune_logreg_report.md` containing best parameters, cross-validation F1, Precision, Recall, and a confusion matrix

#### Scenario: Reproducibility
- **WHEN** the pipeline is run with a fixed random seed and the same dataset
- **THEN** the produced best parameters and CV metrics are reproducible within expected numeric tolerances

## MODIFIED Requirements
### Requirement: Baseline models
The baseline training process SHALL remain available and unchanged; adding the tuning pipeline SHALL NOT remove or alter the existing baseline artifacts.

#### Scenario: Existing baseline preserved
- **WHEN** tuning pipeline is added
- **THEN** existing `models/logreg.joblib`, `models/svm_linear.joblib` remain available unless explicitly replaced with a deliberate migration step
