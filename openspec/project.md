# Project Context

## Purpose
本專案旨在建立一套可重現的垃圾訊息（SMS / 電子郵件）分類流水線，用以辨識 spam 與 ham。短期目標為建立可比較的 baseline（包含 Logistic Regression 與 SVM baseline），中期目標為擴充模型調參、自動化評估與簡易推論 API，以便在實際應用或後續研究中快速驗證改進效益。

## Tech Stack
- 語言與執行環境：Python 3.10+（目前環境為 conda, Python 3.11）
- 資料處理：pandas, numpy
- 特徵工程：scikit-learn (TfidfVectorizer / CountVectorizer)
- 機器學習：scikit-learn (LogisticRegression, LinearSVC, GridSearchCV)
- 模型序列化：joblib
- 自動化/互動：Jupyter Notebook / Python scripts
- (選項) 推論 API：FastAPI 或 Flask

## Project Conventions

### 目錄與檔案規則
- `data/`：原始與處理後資料（git 忽略大型原始資料時請加入 `.gitignore`）
- `models/`：已訓練模型與向量器（joblib 檔案）
- `notebooks/`：實驗性 notebook
- `scripts/`：可執行的資料處理或訓練腳本（例如 `train_baseline.py`）
- `openspec/`：OpenSpec 規格與變更提案

### Code Style
- Python: 使用 Black 格式化（建議 pre-commit hook），命名採 snake_case；函式/模組要有簡短 docstring。
- 測試與 CI: 使用 pytest，測試檔案以 `tests/test_*.py` 命名。

### Architecture Patterns
- 以簡單的 pipeline 為核心：
	1. data load -> 2. preprocess -> 3. feature extraction -> 4. train/evaluate -> 5. export model
- 小型專案優先採用單檔或小模組實作（易理解），除非出現可證明的複雜性需求再抽象化。

### Testing Strategy
- 單元測試：覆蓋前處理函式（tokenize、cleaning）、向量化結果 shape 與少量端到端 smoke test（用 subset 資料跑一個短流程）。
- 評估測試：驗證 pipeline 可產生相同的 CV 結果（在固定 random_state 下）。

### Git Workflow
- Branching：feature 分支（`feature/<short-desc>`）開發，完成後發 PR 至 `main`。
- Commit：使用簡短目前時態/命令式（例如 `add: train script and baseline models`）。
- PR：每個 PR 包含變更摘要、如何測試，以及相關 OpenSpec change id（若相關）。

## Domain Context
- 資料來源樣式：短文字（SMS、短郵件），常包含縮寫、口語、電話號碼、URL 與金錢/獎勵誘導文字。
- 常見特徵：數字、特殊符號、URL、電話號碼、頻繁詞彙（如 win, free, claim）等。
- 標籤不平衡：垃圾訊息比例通常較小（本資料集中約 747 spam / 4827 ham）。模型訓練需注意 recall/precision trade-off。

## Important Constraints
- 隱私與資料使用：確保不將個人識別資訊（PII）外洩或上傳至公共服務；尊重資料授權條款。
- 計算資源：預設可在一般開發機（CPU）上執行；大型網格搜尋需分配更高資源或使用雲端。

## External Dependencies
- `openspec` CLI（已安裝於開發環境，用於管理 proposal/validate/archive）
- PyPI 套件（pandas, scikit-learn, joblib, nltk 等）
- 資料來源：Packt 提供範例 dataset（`sms_spam_no_header.csv`）

## How to run (quick)
1. 建立並啟動 conda 環境（範例：`conda create -n spam python=3.11 && conda activate spam`）
2. 安裝依賴：`pip install -r requirements.txt`
3. 下載資料到 `data/`，執行 `python train_baseline.py`

---

請告訴我是否要把這份內容調整為英文版或補上更詳細的版號/依賴版本鎖定資訊（例如 `pip freeze > requirements.txt`）。
