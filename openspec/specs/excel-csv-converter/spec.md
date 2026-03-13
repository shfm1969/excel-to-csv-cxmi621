# Spec: Excel to CSV Converter (cxmi621)

## Overview
此規格描述如何將指定的 Excel 檔案中的 CSN 欄位匯出為 CSV。本次更新包含支援 `.xlsx` 與 `.xls` 格式，並採用 BDD 描述情境。

## Requirements
- 虛擬環境 `uv`，名稱 `venv`。
- GUI 使用 `tkinter`，要求: 檔案選擇按鈕、路徑標籤、開始按鈕、進度與結果標籤、結束按鈕。800x600 淺藍背景，圓角設計。標題為 "Excel to CSV"。
- 對所選的 `.xlsx` 或 `.xls`，處理其中所有頁面：
  - 第一列為標題，確認 "D欄位" 標題是否為 "CSN"。
  - 取出第二列起 D 欄的內容，並匯出為 CSV。
  - 若有多個頁面，產生的 CSV 檔名需加上編號，如 `aa01_1.csv`, `aa01_2.csv`。
- 開發時提供 `main.py` 以及完整的 `readme.md` 說明。支援後續 PyInstaller 打包。

## BDD Requirements

### Requirement: Excel File Selection
Users need to be able to select both `.xlsx` and `.xls` files from the system interface.

#### Scenario: Selecting an Excel file
- **GIVEN** the user opens the Desktop Application
- **WHEN** the user clicks "選取檔案"
- **THEN** a file dialog opens filtering for `.xlsx` and `.xls` formats
- **AND** the selected file path is displayed on a label

### Requirement: Single Sheet Validation and Processing 
Users need to ensure row 1 column D is "CSN" before extracting data under it.

#### Scenario: Valid worksheet structure
- **GIVEN** an Excel file is loaded with a sheet where column D titled "CSN" in row 1
- **WHEN** the user presses "開始處理"
- **THEN** data from column D (row 2 onwards) is extracted
- **AND** it is written to identically named CSV files indexed by sheet (e.g., `filename_1.csv`)
- **AND** the Progress label updates
- **AND** the Result label displays success

#### Scenario: Invalid worksheet structure
- **GIVEN** an Excel file is loaded where column D is NOT titled "CSN"
- **WHEN** the user presses "開始處理"
- **THEN** the parsing skips this sheet
- **AND** the Result label reflects a warning/error detailing which sheet failed validation

### Requirement: Multi-sheet processing
All sheets within the workbook must undergo the same processing.

#### Scenario: Workbook with three sheets
- **GIVEN** an Excel file with 3 sheets named Sheet1, Sheet2, Sheet3
- **WHEN** processing completes
- **THEN** three CSV files are produced such as `file_1.csv`, `file_2.csv`, `file_3.csv` (only for the valid sheets)

### Requirement: Application Display

#### Scenario: Opening the application
- **GIVEN** the Python process starts
- **WHEN** it initializes
- **THEN** the window displays an 800x600 size
- **AND** the background color is set to light blue
- **AND** UI components are padded and designed with rounded borders
- **AND** the window title sets to "Excel to CSV"
- **AND** the exit button gracefully terminates the process.
