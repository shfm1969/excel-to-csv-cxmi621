# Proposal: Fix Log Result Visibility and Scrollability

## Problem
The current application uses a `ttk.Label` to display processing results. When many files are processed or multiple errors occur, the result text can grow quite long. Because the label is packed above the "Exit" button within a scroll-less frame, long content pushes the "Exit" button below the window's boundary, requiring the user to resize or maximize the window to see it.

## Proposed Change
- Replace the `result_label` (`ttk.Label`) with a scrollable component to handle long output.
- Use a `tk.Text` or `tk.Label` inside a `ScrollableFrame` or similar mechanism.
- Alternatively, modify the layout to ensure the "Exit" button remains fixed at the bottom while the results area is scrollable.
- Ensure the window maintains its 800x600 size and looks consistent with the existing design.

## Impact
- **UI/UX**: Users will be able to see all results by scrolling without losing access to the "Exit" button.
- **Code**: `main.py` UI initialization and result update logic will be modified.
- **Dependencies**: No new external dependencies required (using standard `tkinter` widgets).
