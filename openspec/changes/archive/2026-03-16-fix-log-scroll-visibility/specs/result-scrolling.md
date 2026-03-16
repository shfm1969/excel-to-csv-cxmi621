# Spec Delta: Scrollable Result Log

## Overview
This delta spec updates the UI requirements for displaying processing results to ensure they don't overflow the window or obscure control buttons.

## Requirements
- The result display area MUST handle long text output gracefully.
- A vertical scrollbar MUST be provided when the result text exceeds the dedicated area.
- The "結束程式" (Exit) button MUST remain visible at the bottom of the window at all times, regardless of the length of the results log.
- The dedicated result area should have a consistent height that maintains the overall 800x600 window layout.

## BDD Requirements

### Requirement: Result Area Scrollability
The system SHALL provide a scrollable interface for processing logs and results.

#### Scenario: Long result text overflow
- **GIVEN** the processing completes for many files, resulting in long text output
- **WHEN** the result text is displayed in the result area
- **THEN** a vertical scrollbar appears or becomes active
- **AND** the user can scroll through the entire log
- **AND** the progress label and "結束程式" button are still visible in their original positions.
