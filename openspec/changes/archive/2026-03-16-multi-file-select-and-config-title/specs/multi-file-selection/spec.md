## ADDED Requirements

### Requirement: Multi-File Selection
The system SHALL allow users to select one or more Excel files in a single file dialog operation.

#### Scenario: Selecting multiple Excel files
- **WHEN** the user clicks the file selection button
- **THEN** a file dialog opens with multi-select enabled, filtering for `.xlsx` and `.xls` formats
- **AND** all selected file paths are shown (or a summary count) on the path label

#### Scenario: Selecting a single file (backward compatible)
- **WHEN** the user selects only one file in the multi-select dialog
- **THEN** the application processes it exactly as before

#### Scenario: User cancels the dialog
- **WHEN** the user opens the file dialog and then cancels without selecting any file
- **THEN** no file is loaded and the path label retains its previous value

### Requirement: Batch Processing with Progress
The system SHALL process each selected file sequentially and report per-file progress.

#### Scenario: Processing multiple files
- **WHEN** the user clicks "開始處理" after selecting multiple files
- **THEN** the system processes each file in the order selected
- **AND** the progress label updates to show the current file name and position (e.g., "處理中：file.xlsx (1/3)")
- **AND** upon completion, the result label shows a summary (e.g., "完成：3 個檔案處理完畢")

#### Scenario: One file fails during batch
- **WHEN** one file in the batch has no valid CSN column
- **THEN** that file is skipped with a warning
- **AND** processing continues with the remaining files
- **AND** the final result label lists both successes and failures

### Requirement: Config-Based Application Title
The system SHALL read the application window title from a `config.ini` file located in the project root directory at startup.

#### Scenario: Config file present with valid title
- **WHEN** the application starts and `config.ini` exists with `[app]` section containing `title = Excel_to_CSV_cxmi226_V002`
- **THEN** the window title SHALL be set to `"Excel_to_CSV_cxmi226_V002"`

#### Scenario: Config file missing or unreadable
- **WHEN** the application starts and `config.ini` does not exist or cannot be parsed
- **THEN** the window title SHALL fall back to `"Excel to CSV"`
- **AND** a warning message SHALL be printed to the console

## MODIFIED Requirements

### Requirement: Application Display
The system SHALL set the application window title dynamically from the configuration file instead of a hardcoded string.

#### Scenario: Opening the application
- **WHEN** the Python process starts
- **THEN** the window displays an 800x600 size
- **AND** the background color is set to light blue
- **AND** UI components are padded and designed with rounded borders
- **AND** the window title is read from `config.ini` (key: `[app] title`), defaulting to `"Excel to CSV"` if absent
- **AND** the exit button gracefully terminates the process
