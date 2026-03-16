# Spec: Excel to CSV Converter (cxmi621)

## Overview
此規格描述如何將指定的 Excel 檔案中的 CSN 欄位匯出為 CSV。本次更新包含支援多檔選取、批次處理以及從設定檔讀取視窗標題。

## Requirements
- 虛擬環境 `uv`，名稱 `venv`。
- GUI 使用 `tkinter`，要求: 檔案選擇按鈕（支援多選）、路徑標籤、開始按鈕、進度與結果標籤、結束按鈕。800x600 淺藍背景，圓角設計。標題由 `config.ini` 設定。
- 對所選的一或多個 `.xlsx` 或 `.xls` 檔案，逐一處理其中所有頁面：
  - 第一列為標題，確認 "D欄位" 標題是否為 "CSN"。
  - 取出第二列起 D 欄的內容，並匯出為 CSV。
  - 產出的 CSV 檔案存放於原 Excel 檔案相同目錄。
  - 若檔案有多個頁面，產生的 CSV 檔名需加上編號，如 `aa01_1.csv`, `aa01_2.csv`。
- 支援從專案目錄下的 `config.ini` 讀取 `[app] title` 作為視窗標題。
- 開發時提供 `main.py`、`config.ini` 以及完整的 `readme.md` 說明。支援後續 PyInstaller 打包。

## BDD Requirements

### Requirement: Excel File Selection
Users need to be able to select one or more `.xlsx` and `.xls` files from the system interface.

#### Scenario: Selecting multiple Excel files
- **GIVEN** the user opens the Desktop Application
- **WHEN** the user clicks "選擇檔案（可多選）"
- **THEN** a file dialog opens with multi-select enabled, filtering for `.xlsx` and `.xls` formats
- **AND** all selected file paths are summarized or displayed on a label

#### Scenario: User cancels the selection
- **GIVEN** the file dialog is open
- **WHEN** the user clicks "Cancel" or closes the dialog
- **THEN** no file is loaded and the path label retains its previous value

### Requirement: Batch Processing with Progress
The system SHALL process each selected file sequentially and report per-file progress.

#### Scenario: Processing multiple files
- **WHEN** the user clicks "開始處理" after selecting multiple files
- **THEN** the system processes each file in the order selected
- **AND** the progress label updates to show the current file name and position (e.g., "處理中：file.xlsx (1/3)")
- **AND** upon completion, the result label shows a total success/failure summary

### Requirement: Single Sheet Validation and Processing 
Users need to ensure row 1 column D is "CSN" before extracting data under it.

#### Scenario: Valid worksheet structure
- **GIVEN** an Excel file is loaded with a sheet where column D titled "CSN" in row 1
- **WHEN** the user presses "開始處理"
- **THEN** data from column D (row 2 onwards) is extracted
- **AND** it is written to identically named CSV files indexed by sheet (e.g., `filename_1.csv`)

### Requirement: Multi-sheet processing
All sheets within the workbook must undergo the same processing.

#### Scenario: Workbook with three sheets
- **GIVEN** an Excel file with 3 sheets named Sheet1, Sheet2, Sheet3
- **WHEN** processing completes
- **THEN** three CSV files are produced such as `file_1.csv`, `file_2.csv`, `file_3.csv` (only for the valid sheets)

### Requirement: Config-Based Application Title
The system SHALL read the application window title from a `config.ini` file, ensuring compatibility with both development and frozen (compiled) environments.

#### Scenario: Config file present with valid title
- **WHEN** the application starts and `config.ini` exists with `[app]` section containing `title = Excel_to_CSV_cxmi226_V002`
- **THEN** the window title SHALL be set to `"Excel_to_CSV_cxmi226_V002"`

#### Scenario: Running as a Compiled Executable (Frozen)
- **WHEN** the application is compiled with PyInstaller
- **AND** `config.ini` is located in the same directory as the `.exe` file
- **THEN** the system SHALL correctly resolve the path using `sys.executable` and load the title.

#### Scenario: Config file missing
- **WHEN** the application starts and `config.ini` does not exist in the resolved path
- **THEN** the window title SHALL fall back to `"Excel to CSV"`

### Requirement: Application Display

#### Scenario: Opening the application
- **GIVEN** the Python process starts
- **WHEN** it initializes
- **THEN** the window displays an 800x600 size
- **AND** the background color is set to light blue
- **AND** UI components are padded and designed with rounded borders
- **AND** the window title is loaded dynamically from `config.ini`
- **AND** the exit button gracefully terminates the process.
