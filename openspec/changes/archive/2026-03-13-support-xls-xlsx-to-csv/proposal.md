# Proposal: Support XLS and XLSX to CSV Conversion with GUI

## Problem
使用者需要一個圖形介面 (GUI) 工具，能夠選擇 `.xlsx` 或 `.xls` 格式的 Excel 檔案，並將其特定欄位 (D欄) 資料轉換成 CSV 檔案。目前缺乏一個簡單、直覺的桌面應用程式來自動化處理多個工作表並萃取所需資料的工作。

## Solution
開發一個基於 `tkinter` 的桌面應用程式 (Excel to CSV)，使用 `pandas` 作為資料處理核心。
該程式將允許使用者選擇 `.xlsx` 或 `.xls` 檔案。
程式會讀取每個工作表，驗證第一列 D 欄標題為 "CSN"，然後將第二列起的 D 欄資料取出，並以對應的名稱儲存為 `.csv` 檔案。

## Scope
### In Scope
- 使用 tkinter 建立 GUI (大小 800x600，淺藍色背景，圓角邊框等)。
- 支援選擇 `.xlsx` 和 `.xls` 檔案。
- 驗證標題列 (D欄為 "CSN")。
- 從每個工作表中擷取資料並匯出為多個 `.csv` 檔案 (例如 `aa01_1.csv`, `aa01_2.csv`)。
- 在 GUI 上顯示處理進度和結果。
- 程式註解使用繁體中文，且產出 `readme.md` 說明文件。
- 提供日後以 PyInstaller 打包成 `Excel_to_CSV_cxmi621.exe` 的支援。

### Out of Scope
- 處理非 `.xlsx` 或 `.xls` 格式的檔案 (如 `.txt`, `.json`)。
- 直接上傳到雲端儲存裝置。

## Motivation
手動存取和轉換多個 Excel 工作表中的特定欄位既耗時又容易出錯。提供一個 GUI 工具可以顯著提高使用者的工作效率，自動化處理和匯出所需的 CSV 檔案，確保資料萃取的準確性。

## Impact
- **使用者體驗:** 提供簡單的桌面介面，無須操作指令即可完成轉檔。
- **依賴套件:** 需要安裝 `pandas`, `openpyxl` (用於 xlsx), `xlrd` (用於 xls) 等模組。
