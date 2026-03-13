# Proposal: Excel to CSV Converter (cxmi621)

## Motivation
我們需要一個應用程式來幫助使用者將 Excel 檔案 (.xlsx) 轉換成 CSV 檔案。並且要有圖形使用者介面 (GUI)，讓使用者可以方便地選擇檔案、查看進度並得到結果。

## What is Changing
建立一個全新的 Python 專案，使用 `uv` 進行虛擬環境管理（名稱 `venv`）。程式將使用 `tkinter` 實作 GUI，並使用 `pandas` 處理 Excel 與 CSV。

## Capabilities
### New Capabilities
- `excel-csv-converter`: 提供 GUI 使使用者能選擇 .xlsx，自動分析檔案內所有分頁，提取標題列為 "CSN" 的 "D欄" (從第二列開始)，並另存成同行名稱的 .csv 檔案。包含打包成 .exe 執行檔的考量，但開發時使用 python 直接執行。

### Modified Capabilities
- 無

## Impact
- 新增 `main.py` 處理其邏輯與 GUI 顯示。
- GUI 尺寸為 800x600，背景為淺藍色，邊框圓角。包含選擇檔案、開始處理與結束程式按鈕，以及相應的進度與結果標籤。
- `readme.md` 用於說明程式功能與使用方法。
