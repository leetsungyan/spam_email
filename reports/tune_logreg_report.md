# Logistic Regression Tuning Report

## Best params

{'clf__C': 10.0, 'clf__penalty': 'l2'}


Best CV f1: 0.9478


## Held-out evaluation

Confusion Matrix:

[[966   0]
 [  3 146]]


Classification Report:

              precision    recall  f1-score   support

         ham       1.00      1.00      1.00       966
        spam       1.00      0.98      0.99       149

    accuracy                           1.00      1115
   macro avg       1.00      0.99      0.99      1115
weighted avg       1.00      1.00      1.00      1115

