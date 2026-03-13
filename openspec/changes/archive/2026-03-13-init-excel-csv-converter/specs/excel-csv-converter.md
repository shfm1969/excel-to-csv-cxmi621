# Spec: Excel to CSV Converter (cxmi621)

## Overview
此規格描述如何將指定的 Excel 檔案中的 CSN 欄位匯出為 CSV。

## Requirements
- 虛擬環境 `uv`，名稱 `venv`。
- GUI 使用 `tkinter`，要求: 檔案選擇按鈕、路徑標籤、開始按鈕、進度與結果標籤、結束按鈕。800x600 淺藍背景，能做圓角就做。標題為 "Excel to CSV"。
- 對所選的 .xlsx，處理其中所有頁面：
  - 略過第一列，判斷第二列起 "D欄位" 標題是否等同或可對應 "CSN"？(需求為：第一列是標題列，確認 D 欄標題是 CSN，取第二列起的內容)。
  - 若多頁面，檔名稱加上 `_編號`，如 `aa01_1.csv`, `aa01_2.csv`。
- 開發時提供 `main.py` 以及完整的 `readme.md` 說明。支援後續 PyInstaller 打包。
