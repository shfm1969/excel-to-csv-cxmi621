# Design: Fix CSV Output Naming

## Context
目前的實作在處理 Excel 檔案時，無論工作表數量，都會使用 `filename_index.csv` 的格式輸出。這導致即使只有一個工作表的 Excel 檔案，輸出也會變成 `filename_1.csv`，而不是預期的 `filename.csv`。

## Implementation Details

### CSV 檔名產生邏輯與編碼修正
在 `main.py` 的 `process_excel_thread` 函數中：
1. 取得 `sheets_dict` 的長度 `total_sheets`。
2. 在遍歷工作表時，判斷 `total_sheets`：
   - 若 `total_sheets == 1`：`csv_filename = f"{base_name}.csv"`。
   - 若 `total_sheets > 1`：`csv_filename = f"{base_name}_{index}.csv"`。
3. 將 `to_csv` 的 `encoding` 參數從 `'utf-8-sig'` 修改為 `'utf-8'`。

### 程式碼變更預覽
```python
# 修改前 (檔名與編碼)
csv_filename = f"{base_name}_{index}.csv"
csn_data.to_csv(csv_path, index=False, header=False, encoding='utf-8-sig')

# 修改後
if total_sheets == 1:
    csv_filename = f"{base_name}.csv"
else:
    csv_filename = f"{base_name}_{index}.csv"

csn_data.to_csv(csv_path, index=False, header=False, encoding='utf-8')
```

## Risks / Trade-offs
- 若使用者期望多頁 Excel 的第一個輸出不帶編號，此規則可能需要調整。但目前需求明確指出「多個頁面時加上編號」。
- 改用 `utf-8` 後，部分舊版 Excel 直接開啟 CSV 可能會看到中文亂碼。若發生此情況，需透過 Excel 的「從文字/CSV 匯入」功能並指定編碼。
