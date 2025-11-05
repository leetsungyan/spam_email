Spam classification baseline (Phase1)

Instructions:

1. Create and activate your Python environment (conda recommended).
2. Install dependencies:
   pip install -r requirements.txt
3. Download dataset into `data/` (already done in this workspace).
4. Run baseline training:
   python train_baseline.py


Outputs (local artifacts - not committed):
- models/logreg.joblib
- models/svm_linear.joblib
- models/logreg_tuned.joblib
- models/tfidf_vectorizer.joblib

Note: Model artifacts are excluded from git via `.gitignore` (to avoid committing large binary files). To share models between environments, either:
- upload them as GitHub release assets; or
- store them in artifact storage (S3, GCS) and add a small script to download them during CI or deployment.

Notes:
- The script trains a Logistic Regression and a Linear SVM baseline using TF-IDF features and reports CV F1 scores.
- Adjust hyperparameters inside `train_baseline.py` as needed.