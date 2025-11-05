Spam Classifier API

Quickstart

1. Ensure you have run the training and that `models/logreg_tuned.joblib` and `models/tfidf_vectorizer.joblib` exist.
2. Install requirements: `pip install -r requirements.txt`
3. Run the API locally:

```powershell
# from project root
uvicorn api.app:app --reload --port 8000
```

4. Example request (JSON):

```json
{
  "texts": ["Free entry! Claim your prize now", "Hey, are we meeting today?"]
}
```

Response:

```json
{
  "predictions": [1, 0],
  "labels": ["spam", "ham"],
  "probabilities": [0.98, 0.12]
}
```
