# Design: Scrollable Result Log

## Technical Strategy
We will replace the static `ttk.Label` used for results with a combo of `tk.Text` and `ttk.Scrollbar`. This allows the application to handle any number of result entries without affecting the layout of other buttons.

## UI Components
- **Result Container**: A `tk.Frame` will hold the text widget and scrollbar.
- **Result Text**: A `tk.Text` widget with `height=10` (or similar) to provide a consistent area for logs.
- **Scrollbar**: A vertical `ttk.Scrollbar` linked to the text widget.
- **Styling**: The text widget will have its background set to match the window or be slightly different (e.g., white or light grey) for better readability.

## Implementation Details
1.  **Initialization**:
    - In the UI setup, replace `result_label` with a new `result_text` widget.
    - Set up a scrollbar next to it.
    - Ensure `result_text` uses a monospaced or consistent font.
2.  **Updates**:
    - Modify `process_excel_thread` to:
        - Enable the text widget (`state=tk.NORMAL`).
        - Clear previous content (optional, or append).
        - Insert the new result string.
        - Scroll to the bottom (`see(tk.END)`).
        - Disable the text widget again (`state=tk.DISABLED`).
3.  **Layout**:
    - The `result_text` area will be placed above the "Exit" button but below the "Progress" label.
    - By fixing the `height` of the text widget, the total height of the UI remains predictable.

## Risks & Trade-offs
- `tk.Text` styling might differ from `ttk.Label`. We'll need to manually set the background and font if we want it to blend perfectly.
- Handling `wraplength` in `tk.Text` is done via `wrap='word'`.
