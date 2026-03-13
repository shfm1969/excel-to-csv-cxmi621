# Tasks: Excel to CSV Converter (cxmi621)

## Phase 1: Environment Setup
- [x] 建立虛擬環境：使用 `uv venv venv` 建立，並設定 `.gitignore` 以忽略 `venv` 與其他系統檔案。
- [x] 安裝依賴庫：`pandas`, `openpyxl`（處理 `.xlsx` 必須的引擎）。
- [x] 更新 `requirements.txt`。

## Phase 2: GUI Skeleton
- [x] 建立 `main.py`。
- [x] 匯入 `tkinter` (包含 `ttk`, `filedialog`, `messagebox`)。
- [x] 設計主視窗（標題 "Excel to CSV"，大小 800x600，淺藍色背景，嘗試圓角樣式）。
- [x] 放置必要的按鈕（選擇檔案、開始處理、結束程式）。
- [x] 放置標籤（顯示檔案路徑、進度、處理結果）。

## Phase 3: Core Logic (Excel to CSV)
- [x] 實作讀檔邏輯：選取檔案後將路徑存入變數並更新顯示畫面。
- [x] 實作轉換邏輯：讀取 `.xlsx`，透過 `openpyxl` 引擎以 `pandas` 解析。
- [x] 檢查每頁第一列 D 欄（標題為 "CSN"）。
- [x] 提取從第二列開始的內容（即過濾並取得資料）。
- [x] 輸出至 CSV 檔案（`檔名.csv` 或多頁則 `檔名_1.csv`、`檔名_2.csv`）。

## Phase 4: Integration & UX update
- [x] 把轉換邏輯綁定到 [開始處理] 按鈕。
- [x] 在處理中更新[進度標籤]，完成後更新[結果標籤]。
- [x] 例外處理（如讀檔失敗、欄位不符合時跳出 messagebox 提示）。

## Phase 5: Documentation
- [x] 建立 `readme.md`。
- [x] 撰寫程式功能說明及執行方法。
- [x] 說明如何使用 PyInstaller 打包（如 `pyinstaller --noconsole --onefile excel-to-csv-cxmi621.py`）。
