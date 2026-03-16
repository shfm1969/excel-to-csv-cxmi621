## ADDED Requirements

### Requirement: Frozen Path Resolution
The system SHALL correctly resolve the path to `config.ini` when running as a compiled executable.

#### Scenario: Running as an EXE
- **GIVEN** the application is compiled with PyInstaller
- **WHEN** the application starts
- **THEN** it SHALL check for `config.ini` in the same directory as the executable file
- **AND** it SHALL load the title configuration if found

#### Scenario: Running as a script
- **GIVEN** the application is running via Python interpreter
- **WHEN** the application starts
- **THEN** it SHALL check for `config.ini` in the same directory as `main.py`
- **AND** it SHALL load the title configuration seamlessly
