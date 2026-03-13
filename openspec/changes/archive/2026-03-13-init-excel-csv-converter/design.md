# Design: Excel to CSV Converter (cxmi621)

## Architecture Overview
這是一個單一檔案 (`main.py`) 的 Python 應用程式，使用 `tkinter` 建立圖形使用者介面，並使用 `pandas` 作為資料處理核心。透過 `uv` 來管理虛擬環境。

## Components
### 1. GUI (tkinter)
- **主視窗**: `tk.Tk()` 產生，設定標題為 "Excel to CSV"，大小 800x600，背景淺藍色。因為 tkinter 原生不支援無邊框圓角視窗，會盡可能用 ttk 的 style 或是基本屬性模擬接近圓角或更換 theme 的視覺效果。
- **元件**:
  - `file_button` (挑選檔案)
  - `filepath_label` (顯示路徑)
  - `start_button` (開始處理)
  - `progress_label` (進度)
  - `result_label` (結果)
  - `exit_button` (結束程式)

### 2. 資料處理 (pandas)
- 當觸發 [開始處理]，會讀取指定的 `.xlsx` 檔案，透過 `pd.ExcelFile` 取得所有 sheet_names。
- 尋訪每一個 sheet，用 `pd.read_excel` 讀入。
- 檢查 D 欄（以位置 index = 3 為準，或攔位名稱為 "CSN"）。
- 若通過，提取該欄並將結果存為同目錄下的 `[原檔名]_[編號].csv` (若為多頁面則加編號)。這部分可依據實際需求對新檔名做處理。
- 更新 `progress_label` 和 `result_label` 的狀態。

## Data Flow
1. 使用者點擊選擇檔案 -> 開啟 `filedialog` -> 選擇 `.xlsx`。
2. 點擊轉換 -> 迴圈讀取各 Sheet -> 解析資料 -> 寫出 CSV。
3. 若成功或失敗，捕捉 Exception 顯示在介面上。

## Dependencies
- `python >= 3.9`
- `pandas`
- `openpyxl` (用來解析 .xlsx)
- `pyinstaller` (開發完畢後做打包，平常不放進 runtime dependencies)
