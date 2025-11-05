import importlib.util
import sys
from pathlib import Path
import numpy as np
from sklearn.linear_model import LogisticRegression


def _load_baseline_module():
    file = Path(__file__).resolve().parents[1] / 'scripts' / 'baseline_spam_classification.py'
    spec = importlib.util.spec_from_file_location('baseline_spam_classification', str(file))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def test_vectorize_and_cv():
    baseline = _load_baseline_module()
    texts = ["free win prize", "hello friend", "claim your prize now", "meeting at noon", "win cash now", "are you there"]
    labels = [1, 0, 1, 0, 1, 0]
    X, vec = baseline.vectorize(texts, method='tfidf')
    assert X.shape[0] == len(texts)
    # run cv on small dataset with 3 folds
    model = LogisticRegression(max_iter=1000)
    mean, std = baseline.evaluate_model_cv(model, X, np.array(labels), folds=3)
    assert mean >= 0.0
    assert std >= 0.0
