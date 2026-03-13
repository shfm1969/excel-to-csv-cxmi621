# Tasks: Fix CSV Output Naming

- [x] 1. 修正 `main.py` 中的 CSV 檔名產生邏輯與編碼
  - [x] 1.1 在 `process_excel_thread` 中檢查 `total_sheets`
  - [x] 1.2 實作條件判斷：單頁不加編號，多頁加編號 `_index`
  - [x] 1.3 將 `to_csv` 的編碼改為 `utf-8` 以移除 BOM
- [x] 2. 驗證修正結果
  - [x] 2.1 測試單頁 Excel 檔案輸出是否正確 (應為 `name.csv`)
  - [x] 2.2 測試多頁 Excel 檔案輸出是否正確 (應為 `name_1.csv`, `name_2.csv` ...)
  - [x] 2.3 檢查輸出的 CSV 檔案是否不含 BOM (`EF BB BF`)
