from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import joblib
from pathlib import Path
from typing import List

ROOT = Path(__file__).resolve().parents[1]
MODEL_PATH = ROOT / 'models' / 'logreg_tuned.joblib'
VECT_PATH = ROOT / 'models' / 'tfidf_vectorizer.joblib'

app = FastAPI(title='Spam Classifier API', version='0.1')

class PredictRequest(BaseModel):
    texts: List[str]

class PredictResponse(BaseModel):
    predictions: List[int]
    labels: List[str]
    probabilities: List[float]

# lazy load
_model = None
_vect = None


def _load():
    global _model, _vect
    if _model is None:
        if not MODEL_PATH.exists() or not VECT_PATH.exists():
            raise RuntimeError('Model or vectorizer not found. Run training scripts to produce artifacts.')
        _model = joblib.load(MODEL_PATH)
        _vect = joblib.load(VECT_PATH)
    return _model, _vect


@app.get('/health')
def health():
    return {'status': 'ok'}


@app.post('/predict', response_model=PredictResponse)
def predict(req: PredictRequest):
    try:
        model, vect = _load()
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    texts = req.texts
    X = vect.transform(texts)
    preds = model.predict(X)
    # if model supports predict_proba
    probs = None
    if hasattr(model, 'predict_proba'):
        probs = model.predict_proba(X)[:, 1].tolist()
    else:
        # fallback: use decision_function if available and map to (0,1) via sigmoid
        if hasattr(model, 'decision_function'):
            import math

            scores = model.decision_function(X)
            probs = [1.0 / (1.0 + math.exp(-float(s))) for s in scores]
        else:
            probs = [float(p) for p in preds]

    labels = ['spam' if int(p) == 1 else 'ham' for p in preds]
    return PredictResponse(predictions=[int(p) for p in preds], labels=labels, probabilities=probs)
