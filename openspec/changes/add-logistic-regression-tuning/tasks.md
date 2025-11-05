## 1. Implementation
- [ ] 1.1 新增 `scripts/tune_logreg.py` 腳本：載入資料、支援向量化參數（tfidf/count）、GridSearchCV、輸出最佳參數與報告
- [ ] 1.2 導出最佳模型 `models/logreg_tuned.joblib` 與向量器
- [ ] 1.3 新增 `reports/tune_logreg_report.md` 範例輸出（包含混淆矩陣、Precision/Recall/F1、最佳參數）
- [ ] 1.4 新增或更新測試：確保 tune 腳本能在小型資料集上執行（smoke test）
- [ ] 1.5 更新 `README.md` 與 `openspec` 提案文件，說明如何執行與驗證

## 2. Validation
- [ ] 2.1 執行 `openspec validate add-logistic-regression-tuning --strict` 並修正格式或場景缺失
- [ ] 2.2 請至少一位 reviewer 審閱 proposal

## 3. Rollout / Archive
- [ ] 3.1 合併 PR 並在 CI 執行完畢後，標記變更完成（archive）
- [ ] 3.2 若需要，將 delta 合入 `specs/classification/spec.md` 的正式版本
