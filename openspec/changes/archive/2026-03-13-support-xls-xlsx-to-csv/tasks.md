# Tasks

## 1. Project Setup
- [x] 1.1 Create `main.py` entry point.
- [x] 1.2 Initialize `uv` project dependency management (if not completely done) and add `pandas`, `openpyxl`, `xlrd`.
- [x] 1.3 Add basic `.gitignore` (ignore `venv/`, `__pycache__/`, `.csv` outputs if needed, or simply `venv` as required by spec).

## 2. Frontend (GUI Development)
- [x] 2.1 Import `tkinter` and `tkinter.filedialog`, `tkinter.messagebox` to `main.py`.
- [x] 2.2 Configure the main window properties: title "Excel to CSV", size `800x600`, bg `#ADD8E6` (light blue).
- [x] 2.3 Implement rounded corner styling (via `ttk.Style` or Canvas).
- [x] 2.4 Add "選擇檔案" (Select File) button and file path display label.
- [x] 2.5 Add "開始處理" (Start Process) button.
- [x] 2.6 Add Progress and Result tags/labels.
- [x] 2.7 Add an Exit button that safely destroys the window.

## 3. Backend (Data Processing logic) 
- [x] 3.1 Write `select_file()` function triggered by the "選擇檔案" button, filtering `*.xlsx` and `*.xls`.
- [x] 3.2 Write `process_excel()` triggered by "開始處理" button.
- [x] 3.3 Inside `process_excel()`, load the workbook using `pandas.read_excel(sheet_name=None)` to parse all sheets.
- [x] 3.4 Iterate over the parsed sheets dict.
- [x] 3.5 Validate each sheet: check if the first row (headers) in column D (index 3) is "CSN". Let the Result label reflect sheets that failed validation.
- [x] 3.6 Extract D column data (index 3) from row 2 onwards.
- [x] 3.7 Output to `.csv` sequentially numbered per sheet index (e.g. `filename_1.csv`).
- [x] 3.8 Update the Progress label dynamically using `root.update()`.
- [x] 3.9 Render success/failure counts on the Result label after all sheets finish processing.

## 4. Documentation and Finalization
- [x] 4.1 Create `readme.md` detailing functionality (how to select file, process, interpret results, build exe) in Traditional Chinese.
- [x] 4.2 Verify fully traditional Chinese comments across `.py` codebase.
- [x] 4.3 Ensure `PyInstaller` command documentation is clearly noted in `readme.md`.
