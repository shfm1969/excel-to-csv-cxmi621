# BDD Requirements

## Requirement: Excel File Selection
Users need to be able to select both `.xlsx` and `.xls` files from the system interface.

### Scenario: Selecting an Excel file
- **GIVEN** the user opens the Desktop Application
- **WHEN** the user clicks "選取檔案"
- **THEN** a file dialog opens filtering for `.xlsx` and `.xls` formats
- **AND** the selected file path is displayed on a label

## Requirement: Single Sheet Validation and Processing 
Users need to ensure row 1 column D is "CSN" before extracting data under it.

### Scenario: Valid worksheet structure
- **GIVEN** an Excel file is loaded with a sheet where column D titled "CSN" in row 1
- **WHEN** the user presses "開始處理"
- **THEN** data from column D (row 2 onwards) is extracted
- **AND** it is written to identically named CSV files indexed by sheet (e.g., `filename_1.csv`)
- **AND** the Progress label updates
- **AND** the Result label displays success

### Scenario: Invalid worksheet structure
- **GIVEN** an Excel file is loaded where column D is NOT titled "CSN"
- **WHEN** the user presses "開始處理"
- **THEN** the parsing skips this sheet
- **AND** the Result label reflects a warning/error detailing which sheet failed validation

## Requirement: Multi-sheet processing
All sheets within the workbook must undergo the same processing.

### Scenario: Workbook with three sheets
- **GIVEN** an Excel file with 3 sheets named Sheet1, Sheet2, Sheet3
- **WHEN** processing completes
- **THEN** three CSV files are produced such as `file_1.csv`, `file_2.csv`, `file_3.csv` (only for the valid sheets)

## Requirement: Application Display
Provide specific visuals and control formats.

### Scenario: Opening the application
- **GIVEN** the Python process starts
- **WHEN** it initializes
- **THEN** the window displays an 800x600 size
- **AND** the background color is set to light blue
- **AND** UI components are padded and designed with rounded borders
- **AND** the window title sets to "Excel to CSV"
- **AND** the exit button gracefully terminates the process.
