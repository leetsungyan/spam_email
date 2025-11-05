# Baseline Report

## Data

Total samples: 5574  

Class distribution:

| label   |   count |
|:--------|--------:|
| ham     |    4827 |
| spam    |     747 |


## Cross-validation results (5-fold)

- Logistic Regression F1 mean ± std: 0.8010 ± 0.0378

- Linear SVM F1 mean ± std: 0.9498 ± 0.0102


## Held-out evaluation (SVM)

### Confusion Matrix

[[966   0]
 [  0 149]]


### Classification Report

              precision    recall  f1-score   support

         ham       1.00      1.00      1.00       966
        spam       1.00      1.00      1.00       149

    accuracy                           1.00      1115
   macro avg       1.00      1.00      1.00      1115
weighted avg       1.00      1.00      1.00      1115

