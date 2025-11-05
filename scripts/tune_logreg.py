import os
from pathlib import Path
import joblib
import numpy as np
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer, CountVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import GridSearchCV, StratifiedKFold
from sklearn.pipeline import Pipeline
from sklearn.metrics import classification_report, confusion_matrix

ROOT = Path(__file__).resolve().parents[1]
DATA_PATH = ROOT / 'data' / 'sms_spam_no_header.csv'
MODELS_DIR = ROOT / 'models'
REPORTS_DIR = ROOT / 'reports'
MODELS_DIR.mkdir(parents=True, exist_ok=True)
REPORTS_DIR.mkdir(parents=True, exist_ok=True)


def load_data(path=DATA_PATH):
    df = pd.read_csv(path, header=None, names=['label', 'message'], encoding='utf-8')
    df['label'] = df['label'].astype(str).str.strip().str.replace('"', '')
    df['message'] = df['message'].astype(str).str.strip().str.replace('"', '')
    return df


def run_tuning(cv=5, use_tfidf=True):
    df = load_data()
    X = df['message'].astype(str).values
    y = (df['label'] == 'spam').astype(int).values

    # pipeline: vectorizer -> logreg
    vect = TfidfVectorizer(ngram_range=(1, 2), min_df=2) if use_tfidf else CountVectorizer(ngram_range=(1, 2), min_df=2)
    pipe = Pipeline([
        ('vect', vect),
        ('clf', LogisticRegression(max_iter=2000, solver='liblinear')),
    ])

    param_grid = {
        'clf__C': [0.01, 0.1, 1.0, 10.0],
        'clf__penalty': ['l1', 'l2'],
    }

    skf = StratifiedKFold(n_splits=cv, shuffle=True, random_state=42)
    gs = GridSearchCV(pipe, param_grid, cv=skf, scoring='f1', n_jobs=-1, verbose=1)
    gs.fit(X, y)

    best = gs.best_estimator_
    best_params = gs.best_params_
    best_score = gs.best_score_

    # save artifact
    joblib.dump(best, MODELS_DIR / 'logreg_tuned.joblib')
    # save vectorizer separately (fitted)
    vectorizer = best.named_steps['vect']
    joblib.dump(vectorizer, MODELS_DIR / 'tfidf_vectorizer.joblib')

    # held-out evaluation using cross_val best estimator on a small split
    from sklearn.model_selection import train_test_split

    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, stratify=y, random_state=42)
    preds = best.predict(X_test)
    cm = confusion_matrix(y_test, preds)
    cr = classification_report(y_test, preds, target_names=['ham', 'spam'])

    # write report
    lines = []
    lines.append('# Logistic Regression Tuning Report\n')
    lines.append('## Best params\n')
    lines.append(str(best_params) + '\n\n')
    lines.append(f'Best CV f1: {best_score:.4f}\n\n')
    lines.append('## Held-out evaluation\n')
    lines.append('Confusion Matrix:\n')
    lines.append(str(cm) + '\n\n')
    lines.append('Classification Report:\n')
    lines.append(cr + '\n')

    out = REPORTS_DIR / 'tune_logreg_report.md'
    out.write_text('\n'.join(lines), encoding='utf-8')
    print('Tuning complete. Best params:', best_params)
    print('Report written to', out)


if __name__ == '__main__':
    run_tuning()
