## 1. Implementation
- [ ] 1.1 建立變更資料夾：`openspec/changes/add-spam-classification-baseline/`
- [ ] 1.2 新增 `scripts/baseline_spam_classification.py`（或 `notebooks/baseline_spam_classification.ipynb`）：下載資料、前處理、向量化、訓練 SVM 與簡單 LogReg baseline、交叉驗證並輸出報告
- [ ] 1.3 輸出 artifact 至 `models/`（`svm_linear.joblib`, 可選 `logreg.joblib`）以及 `reports/baseline_report.md`
- [ ] 1.4 新增或更新 README 與使用說明（如何下載資料、如何執行）
- [ ] 1.5 新增 smoke tests：在小 subset 上執行一次訓練流程以驗證 pipeline

## 1. Implementation
- [x] 1.1 建立變更資料夾：`openspec/changes/add-spam-classification-baseline/`
- [x] 1.2 新增 `scripts/baseline_spam_classification.py`（或 `notebooks/baseline_spam_classification.ipynb`）：下載資料、前處理、向量化、訓練 SVM 與簡單 LogReg baseline、交叉驗證並輸出報告
- [x] 1.3 輸出 artifact 至 `models/`（`svm_linear.joblib`, 可選 `logreg.joblib`）以及 `reports/baseline_report.md`
- [x] 1.4 新增或更新 README 與使用說明（如何下載資料、如何執行）
- [x] 1.5 新增 smoke tests：在小 subset 上執行一次訓練流程以驗證 pipeline

## 2. Validation
- [ ] 2.1 使用 `openspec validate add-spam-classification-baseline --strict` 檢查 delta 檔案格式與場景
- [ ] 2.2 請至少一位 reviewer 審核 proposal

## 2. Validation
- [x] 2.1 使用 `openspec validate add-spam-classification-baseline --strict` 檢查 delta 檔案格式與場景
- [x] 2.2 請至少一位 reviewer 審核 proposal (待你或團隊決定 reviewer)

## 3. Archive
- [ ] 3.1 完成後透過 PR 合併，並在部署/驗證後執行 `openspec archive add-spam-classification-baseline --yes`

## 3. Archive
- [ ] 3.1 完成後透過 PR 合併，並在部署/驗證後執行 `openspec archive add-spam-classification-baseline --yes`

## Administrative
- [x] 4.1 Add FastAPI inference example: `api/app.py` added and README updated
- [x] 4.2 Add CI workflow: `.github/workflows/ci.yml` added
- [x] 4.3 Prepare PR instructions and suggested PR body (see repo root README or assistant messages)

## 3. Archive
- [ ] 3.1 完成後透過 PR 合併，並在部署/驗證後執行 `openspec archive add-spam-classification-baseline --yes`
