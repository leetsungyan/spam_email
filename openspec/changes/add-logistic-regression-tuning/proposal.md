## Why
目前已有 Logistic Regression 與 SVM baseline（Phase1），觀察到 Logistic Regression 的 CV F1 明顯落後 SVM。為了讓 Logistic Regression 成為可比較且可解釋的生產候選模型，我們需要新增一個「Logistic Regression 超參數調整與評估流水線」，以系統化地搜尋最佳正則化與特徵設定，並產生可重現的報告。

## What Changes
- 新增一個變更目錄 `changes/add-logistic-regression-tuning/`
- 在變更中加入：`proposal.md`（本檔）、`tasks.md`（實作清單）、以及對應的 spec delta（`specs/classification/spec.md`）
- 新增腳本/程式碼：`scripts/tune_logreg.py`（或 notebook），支援 GridSearchCV、交叉驗證報表輸出、並可匯出最佳模型與向量器
- CI/流程：在本地或 CI 中能以 `python scripts/tune_logreg.py --config ...` 執行並產出 `reports/tune_logreg_report.md` 與 artifact（`models/logreg_tuned.joblib`）

## Impact
- Affected specs: `classification` capability (新增要求：Logistic Regression 調參與驗證流程)
- Affected code: `scripts/`, `models/`, `notebooks/`（新增或擴充）
- Non-breaking: 此變更為新增能力，不會破壞既有 baseline 腳本

