## ADDED Requirements

### Requirement: Config File Existence
The system SHALL include a `config.ini` file in the project root directory with the `[app]` section and `title` key pre-configured.

#### Scenario: Default config file shipped with project
- **WHEN** a user installs or clones the project
- **THEN** `config.ini` EXISTS in the project root with default content:
  ```
  [app]
  title = Excel_to_CSV_cxmi226_V002
  ```

### Requirement: Dynamic Title Loading at Startup
The system SHALL read `config.ini` at application startup and apply the title value to the main window.

#### Scenario: Successfully reading title from config
- **WHEN** the application starts and `config.ini` is present with `[app] title = Excel_to_CSV_cxmi226_V002`
- **THEN** `root.title()` SHALL be called with the value `"Excel_to_CSV_cxmi226_V002"`

#### Scenario: Config file not found
- **WHEN** the application starts and `config.ini` does not exist in the project root
- **THEN** the application SHALL NOT crash
- **AND** the window title SHALL default to `"Excel to CSV"`
- **AND** a warning line SHALL be printed to stdout or stderr

#### Scenario: Config file malformed or missing key
- **WHEN** `config.ini` exists but is missing the `[app]` section or `title` key
- **THEN** the application SHALL NOT crash
- **AND** the window title SHALL default to `"Excel to CSV"`
- **AND** a warning line SHALL be printed to stdout or stderr
