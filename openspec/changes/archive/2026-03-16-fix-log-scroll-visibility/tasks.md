# Tasks: Implement Scrollable Result Log

- [x] **1. UI Refactoring in `main.py`**
    - [x] Create a `result_frame` to contain the log display.
    - [x] Add a `tk.Text` widget (`result_text`) with `height=10` and `wrap='word'`.
    - [x] Add a `ttk.Scrollbar` and link it to `result_text`.
    - [x] Set `result_text` initial state to `DISABLED`.
    - [x] Position the frame appropriately within the main UI layout.

- [x] **2. Update Logic for Result Updates**
    - [x] Modify `select_file` to clear `result_text` when new files are selected.
    - [x] Update `process_excel_thread` to use `result_text` methods (`insert`, `delete`, `see`) instead of `result_label.config`.
    - [x] Ensure state toggling (`NORMAL`/`DISABLED`) around text updates.

- [x] **3. Polishing & Styles**
    - [x] Adjust padding and margins to match existing UI design.
    - [x] Reduce vertical paddings and text box height to fit 800x600 window.
    - [x] Verify font consistency with other labels.

- [ ] **4. Final Verification**
    - [ ] Launch `main.py`.
    - [ ] Process multiple files to trigger scrolling.
    - [ ] Confirm the "結束程式" button remains reachable and visible at 800x600 resolution.
