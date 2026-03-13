# Design Document: Support XLS and XLSX to CSV Conversion with GUI

## Context
This project `excel-to-csv-cxmi621` automates the extraction of CSN data from an Excel workbook and exports them as CSV files. It requires handling both modern `.xlsx` and legacy `.xls` formats using the `pandas` library, alongside a user-friendly GUI built with `tkinter`.

## Goals
- Support `.xlsx` and `.xls` files natively within the application.
- Efficiently read each sheet of the workbook and locate column D.
- Perform validation that column D is labeled as "CSN" in row 1.
- Write row 2 onwards of column D to CSV files, named `filename_1.csv`, `filename_2.csv` corresponding to the sheet index.
- Present a graphical interface with an 800x600 window, light blue background, rounded borders (using modern ttk styles or Canvas), and buttons for Selection, Start, and Exit.
- Display relevant status tags (File path, Progress, Result).
- Maintain source code entirely with Traditional Chinese comments. 

## Non-Goals
- Full data manipulation or editing capabilities directly in the application.
- Compatibility with macOS or Linux platforms natively, though python code may work cross-platform.

## Proposed Architecture
The application runs entirely locally.
1. **Frontend (GUI Layer)**: `tkinter` forms the backbone of the application interface.
    - `tkinter.filedialog` to fetch `*.xlsx` and `*.xls` files.
    - `ttk.Style` for rounded corner approximations or color configurations.
2. **Backend (Data Processing Layer)**: 
    - `pandas.read_excel(file_path, sheet_name=None)` to extract a dictionary of dataframes mapped to each sheet name, reading all sheets natively.
    - `pandas.DataFrame.to_csv()` to write CSV files cleanly.
3. **Threading**: To keep the GUI responsive during heavy data processes, background processing should ideally run on a separate thread, although sequential processing using `.update_idletasks()` may suffice since the datasets aren't specified as massive.

## API / Interfaces
- **main.py**: Single file script incorporating both GUI layout and Pandas processing functions.
```python
def select_file():
    # File dialog looking for .xlsx and .xls
def process_data(file_path):
    # Pandas processing logic per sheet
```

## Decisions
- **Pandas Engines:** Use `openpyxl` for `.xlsx` and `xlrd` for `.xls`. This necessitates these dependencies within the `uv` environment.
- **Handling CSN:** Specifically accessing `df.iloc[:, 3]` (0-indexed 3 is D) and verifying the column title is "CSN". We skip writing to CSV if the validation fails.
- **Handling Multi-sheets:** Iterate through the dict of DataFrames returned by `read_excel`. Add an index to the original filename `pathlib.Path(file_path).stem + "_" + str(i+1) + ".csv"`.

## Risks / Trade-offs
- **Legacy `xlrd` Engine:** Dependency on `xlrd`. Recent versions of `xlrd` have dropped `.xlsx` support, meaning we must use both `xlrd` (for `.xls`) AND `openpyxl` (for `.xlsx`). 
- **Large Files:** Very large Excel files might cause the `tkinter` mainloop to freeze temporarily. We will handle progress updates synchronously with `.update()` to mitigate freezing.
