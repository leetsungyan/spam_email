## Why
最終目標為以 Logistic Regression 建立可解釋且可部署的垃圾郵件（spam）分類系統，但在開始精細調參與模型選擇前，我們需要一個穩健的 baseline 供比較。Phase1 將先建立一個簡單且可重現的 SVM baseline（文字向量化 + Linear SVM），以快速量化基準表現並確保資料處理流程與評估管線可運行。

## What Changes
- 新增變更：`add-spam-classification-baseline`，在 `openspec/changes/` 下建立 proposal、tasks 與 spec delta。
- 建立 Phase1 baseline 腳本（或 notebook）以：
  - 從資料來源下載並載入 CSV（https://raw.githubusercontent.com/PacktPublishing/Hands-On-Artificial-Intelligence-for-Cybersecurity/refs/heads/master/Chapter03/datasets/sms_spam_no_header.csv）
  - 執行清洗與前處理（小寫化、去除外部雜訊、簡單 tokenization）
  - 使用 TF-IDF / Count 向量化（支援 n-grams）
  - 訓練 Linear SVM baseline 與一個簡單的 Logistic Regression baseline（供日後比較）
  - 以 stratified k-fold 交叉驗證報告指標（Precision/Recall/F1、混淆矩陣、ROC-AUC）
  - 匯出 artifact：`models/svm_linear.joblib`、`models/logreg.joblib`（若訓練）、`models/tfidf_vectorizer.joblib`、以及 `reports/baseline_report.md`
- 在 proposal 中保留後續 Phase2 的占位，暫時不填內容（如使用者要求）

## Impact
- Affected specs: 新增或擴充 `classification` 能力（baseline 與評估流程）
- Affected code: `scripts/` 或 `notebooks/` 中新增 baseline 實作、`models/` 與 `reports/` 目錄
- Non-breaking: 本變更為新增 baseline 與報告，不會移除現有功能

## Acceptance Criteria
- 可執行的 baseline 腳本或 notebook，能在本地環境跑完並輸出 model artifacts 與報告
- 報告至少包含：class distribution、cross-validation F1（spam）、混淆矩陣、precision/recall
- 原始資料下載步驟在 README 或 scripts 中明確記載

## Data Source
- 使用資料：Packt 提供的 SMS spam 範例
  - Raw CSV: https://raw.githubusercontent.com/PacktPublishing/Hands-On-Artificial-Intelligence-for-Cybersecurity/refs/heads/master/Chapter03/datasets/sms_spam_no_header.csv

## Timeline (估計)
- Phase1（baseline）：2–4 個工作天（資料檢視、腳本撰寫、簡單評估報告）
- Phase2（占位）：待定

## Notes
- 雖然最終目標是以 Logistic Regression 為主，但 Phase1 使用 SVM 建立 baseline 是常見做法，其結果可作為之後 LogReg 調參的參考。若你希望 Phase1 只訓練 SVM 或只訓練 LogReg，請告知。

## Implementation status
- Phase1 baseline 已完成並在本地驗證：已建立並執行 `scripts/baseline_spam_classification.py`，產生 models 與 reports（見下方產物）。
- 已新增並執行 Logistic Regression 調參腳本 `scripts/tune_logreg.py`，並產生 `models/logreg_tuned.joblib` 與 `reports/tune_logreg_report.md`。

### Artifacts produced
- `models/svm_linear.joblib`
- `models/logreg.joblib`
- `models/logreg_tuned.joblib`
- `models/tfidf_vectorizer.joblib`
- `reports/baseline_report.md`
- `reports/tune_logreg_report.md`

### Validation
- 已執行：`openspec validate add-spam-classification-baseline --strict` → 验证通過
- 已執行本地 smoke test（pytest）→ 1 passed

如果你想，我可以幫你把這些變更包成 branch 並建立 PR（`open-pr`），或把報告摘要放進 proposal 供 reviewer 閱覽（`attach-report`）。
