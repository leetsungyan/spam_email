import os
import sys
import joblib
import pandas as pd
import numpy as np
from pathlib import Path
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.svm import LinearSVC
from sklearn.model_selection import StratifiedKFold, cross_val_score, train_test_split
from sklearn.metrics import classification_report, confusion_matrix
import requests

DATA_URL = "https://raw.githubusercontent.com/PacktPublishing/Hands-On-Artificial-Intelligence-for-Cybersecurity/refs/heads/master/Chapter03/datasets/sms_spam_no_header.csv"
ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = ROOT / "data"
MODELS_DIR = ROOT / "models"
REPORTS_DIR = ROOT / "reports"

for d in (DATA_DIR, MODELS_DIR, REPORTS_DIR):
    d.mkdir(parents=True, exist_ok=True)

CSV_PATH = DATA_DIR / "sms_spam_no_header.csv"


def download_data_if_missing(path=CSV_PATH, url=DATA_URL):
    if path.exists():
        print(f"Dataset already exists at {path}")
        return
    print(f"Downloading dataset from {url} to {path} ...")
    r = requests.get(url, timeout=30)
    r.raise_for_status()
    path.write_bytes(r.content)
    print("Download complete.")


def load_data(path=CSV_PATH):
    df = pd.read_csv(path, header=None, names=["label", "message"], encoding="utf-8")
    # remove surrounding quotes if present
    df['label'] = df['label'].astype(str).str.strip().str.replace('"', '')
    df['message'] = df['message'].astype(str).str.strip().str.replace('"', '')
    return df


def vectorize(texts, method='tfidf'):
    if method == 'tfidf':
        vec = TfidfVectorizer(ngram_range=(1, 2), min_df=2)
    else:
        from sklearn.feature_extraction.text import CountVectorizer

        vec = CountVectorizer(ngram_range=(1, 2), min_df=2)
    X = vec.fit_transform(texts)
    return X, vec


def evaluate_model_cv(model, X, y, folds=5):
    skf = StratifiedKFold(n_splits=folds, shuffle=True, random_state=42)
    scores = cross_val_score(model, X, y, cv=skf, scoring='f1')
    return float(np.mean(scores)), float(np.std(scores))


def save_report(report_text: str, out_path=None):
    out = REPORTS_DIR / "baseline_report.md" if out_path is None else Path(out_path)
    out.write_text(report_text, encoding='utf-8')
    print(f"Wrote report to {out}")


def run_baseline(
    csv_path=CSV_PATH,
    download=True,
    vectorizer_method='tfidf',
    model_mode='both',
    cv_folds=5,
    out_models_dir=MODELS_DIR,
    out_reports_dir=REPORTS_DIR,
):
    if download:
        download_data_if_missing(csv_path)
    df = load_data(csv_path)
    print("Loaded dataset. Class distribution:")
    print(df['label'].value_counts())

    # prepare labels
    y = (df['label'] == 'spam').astype(int).values
    texts = df['message'].astype(str).values

    print("Vectorizing texts...")
    X, vec = vectorize(texts, method=vectorizer_method)

    # models
    logreg = LogisticRegression(max_iter=1000)
    svm = LinearSVC(max_iter=10000)

    results = {}
    if model_mode in ('logreg', 'both'):
        print("Evaluating Logistic Regression (CV f1)...")
        lr_mean, lr_std = evaluate_model_cv(logreg, X, y, folds=cv_folds)
        results['logreg_mean'] = lr_mean
        results['logreg_std'] = lr_std
        print(f"LogReg CV F1 mean: {lr_mean:.4f} ± {lr_std:.4f}")

    if model_mode in ('svm', 'both'):
        print("Evaluating Linear SVM (CV f1)...")
        svm_mean, svm_std = evaluate_model_cv(svm, X, y, folds=cv_folds)
        results['svm_mean'] = svm_mean
        results['svm_std'] = svm_std
        print(f"SVM CV F1 mean: {svm_mean:.4f} ± {svm_std:.4f}")

    print("Fitting models on full data and saving artifacts...")
    if model_mode in ('logreg', 'both'):
        logreg.fit(X, y)
        joblib.dump(logreg, out_models_dir / "logreg.joblib")
    if model_mode in ('svm', 'both'):
        svm.fit(X, y)
        joblib.dump(svm, out_models_dir / "svm_linear.joblib")
    joblib.dump(vec, out_models_dir / "tfidf_vectorizer.joblib")

    # create a small train/test split for a held-out confusion matrix (use SVM if present else LogReg)
    eval_model = svm if model_mode in ('svm', 'both') else logreg
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, stratify=y, random_state=42
    )
    preds = eval_model.predict(X_test)
    cm = confusion_matrix(y_test, preds)
    cr = classification_report(y_test, preds, target_names=["ham", "spam"])

    report_lines = []
    report_lines.append("# Baseline Report\n")
    report_lines.append("## Data\n")
    report_lines.append(f"Total samples: {len(df)}  \n")
    # to_markdown requires tabulate
    try:
        report_lines.append(f"Class distribution:\n\n{df['label'].value_counts().to_markdown()}\n\n")
    except Exception:
        report_lines.append(f"Class distribution:\n\n{df['label'].value_counts().to_string()}\n\n")
    report_lines.append("## Cross-validation results ({}-fold)\n".format(cv_folds))
    if 'logreg_mean' in results:
        report_lines.append(f"- Logistic Regression F1 mean ± std: {results['logreg_mean']:.4f} ± {results['logreg_std']:.4f}\n")
    if 'svm_mean' in results:
        report_lines.append(f"- Linear SVM F1 mean ± std: {results['svm_mean']:.4f} ± {results['svm_std']:.4f}\n")
    report_lines.append("\n## Held-out evaluation (selected model)\n")
    report_lines.append("### Confusion Matrix\n")
    report_lines.append(str(cm) + "\n\n")
    report_lines.append("### Classification Report\n")
    report_lines.append(cr + "\n")

    report_text = "\n".join(report_lines)
    save_report(report_text, out_reports_dir / "baseline_report.md")
    print("All done.")


def _cli():
    import argparse

    p = argparse.ArgumentParser(description='Baseline spam classification script')
    p.add_argument('--no-download', action='store_true', help='Do not download dataset')
    p.add_argument('--vectorizer', choices=['tfidf', 'count'], default='tfidf')
    p.add_argument('--model', choices=['svm', 'logreg', 'both'], default='both')
    p.add_argument('--cv-folds', type=int, default=5)
    p.add_argument('--outdir', type=str, default=str(Path(__file__).resolve().parents[1]))
    args = p.parse_args()

    # derive directories
    root = Path(args.outdir)
    run_baseline(
        csv_path=CSV_PATH,
        download=(not args.no_download),
        vectorizer_method=args.vectorizer,
        model_mode=args.model,
        cv_folds=args.cv_folds,
        out_models_dir=root / 'models',
        out_reports_dir=root / 'reports',
    )


if __name__ == '__main__':
    try:
        _cli()
    except Exception as e:
        print("Error:", e)
        sys.exit(1)
