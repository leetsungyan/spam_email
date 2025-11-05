import os
import streamlit as st
import joblib
from pathlib import Path
import numpy as np
import requests

ROOT = Path(__file__).resolve().parents[0]
MODELS_DIR = ROOT / 'models'
MODEL_PATHS = [MODELS_DIR / 'logreg_tuned.joblib', MODELS_DIR / 'logreg.joblib', MODELS_DIR / 'svm_linear.joblib']
VECT_PATH = MODELS_DIR / 'tfidf_vectorizer.joblib'


def _download_from_github_release(filename: str) -> bool:
    """Attempt to download filename from a GitHub release.

    Expects environment variables: GITHUB_USER, GITHUB_REPO (defaults to 'spam_email'), RELEASE_TAG (defaults to 'v0.1').
    Returns True if downloaded, False otherwise.
    """
    owner = os.getenv('GITHUB_USER')
    repo = os.getenv('GITHUB_REPO', 'spam_email')
    tag = os.getenv('RELEASE_TAG', 'v0.1')
    if not owner:
        return False
    url = f"https://github.com/{owner}/{repo}/releases/download/{tag}/{filename}"
    try:
        r = requests.get(url, timeout=30)
        if r.status_code == 200:
            outp = MODELS_DIR / filename
            outp.write_bytes(r.content)
            return True
    except Exception:
        return False
    return False

@st.cache_resource
def load_model_and_vectorizer():
    model = None
    vect = None
    for p in MODEL_PATHS:
        if p.exists():
            try:
                model = joblib.load(p)
                break
            except Exception:
                continue
    if not VECT_PATH.exists():
        # try to download vectorizer from GitHub release if env configured
        VECT_NAME = VECT_PATH.name
        downloaded = _download_from_github_release(VECT_NAME)
        if not downloaded and not VECT_PATH.exists():
            return None, None, 'vectorizer missing'
    try:
        vect = joblib.load(VECT_PATH)
    except Exception as e:
        return None, None, f'vectorizer load error: {e}'
    if model is None:
        # attempt to download model artifacts from GitHub release
        for m in [p.name for p in MODEL_PATHS]:
            downloaded = _download_from_github_release(m)
            if downloaded:
                # try load again
                for p in MODEL_PATHS:
                    if p.exists():
                        try:
                            model = joblib.load(p)
                            break
                        except Exception:
                            continue
                if model is not None:
                    break
        if model is None:
            return None, None, 'model missing'
    return model, vect, None


def predict_texts(model, vect, texts):
    X = vect.transform(texts)
    preds = model.predict(X)
    if hasattr(model, 'predict_proba'):
        probs = model.predict_proba(X)[:, 1]
    elif hasattr(model, 'decision_function'):
        import math
        scores = model.decision_function(X)
        probs = 1.0/(1.0+np.exp(-scores))
    else:
        probs = np.zeros(len(preds))
    return preds, probs


def main():
    st.set_page_config(page_title='Spam Classifier', page_icon='📨')
    st.title('Spam classifier demo')
    st.write('This app loads a trained classifier and a TF-IDF vectorizer from `models/` and performs spam prediction on input text.')

    model, vect, err = load_model_and_vectorizer()
    if err:
        st.error(f'Model/vectorizer not ready: {err}')
        st.info('Make sure the trained model and vectorizer are present under the `models/` directory (e.g. logreg_tuned.joblib and tfidf_vectorizer.joblib).')
        st.stop()

    example = st.text_area('Enter one or more messages (one per line):', value='Free entry! Claim your prize now\nHey, are we meeting later?')
    submit = st.button('Predict')
    if submit:
        texts = [t.strip() for t in example.splitlines() if t.strip()]
        if not texts:
            st.warning('Please enter at least one message.')
        else:
            preds, probs = predict_texts(model, vect, texts)
            rows = []
            for t, p, pr in zip(texts, preds, probs):
                label = 'spam' if int(p) == 1 else 'ham'
                rows.append({'text': t, 'label': label, 'probability': float(pr)})
            import pandas as pd
            st.table(pd.DataFrame(rows))

    st.markdown('---')
    st.markdown('Notes:')
    st.markdown('- If you get a model/vectorizer missing error, either commit the artifacts to the repo (not recommended for large files) or host them externally and modify this app to download them at startup.')
    st.markdown('- To run locally: `pip install -r requirements.txt` then `streamlit run streamlit_app.py`')

if __name__ == '__main__':
    main()
