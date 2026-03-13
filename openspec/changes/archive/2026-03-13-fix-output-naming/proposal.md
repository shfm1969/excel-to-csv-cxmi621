# Proposal: Fix CSV Output Naming

## Why
目前程式在輸出 CSV 時，不論 Excel 中有幾個工作表（Sheet），都會在檔名加上編號（例如 `file_1.csv`）。這不符合需求中「單一工作表時應與原檔名同名」以及「多個工作表時才加上編號」的規範。此外，需要確保遺漏的 CSV 輸出邏輯完全符合需求。

## What
修正 `main.py` 中的 CSV 檔名產生邏輯與編碼：
1. 若 Excel 只有一個工作表，輸出檔名應為 `原檔名.csv`。
2. 若 Excel 有多個工作表，輸出檔名應為 `原檔名_1.csv`, `原檔名_2.csv` 等。
3. 修正 CSV 編碼，從 `utf-8-sig` 改為 `utf-8` 以移除檔案開頭的 BOM (EF BB BF)。

## Types
- Bug Fix

## Impact
- `main.py`: 修正 `process_excel_thread` 函數中的檔名生成邏輯，並修改 CSV 儲存編碼。
