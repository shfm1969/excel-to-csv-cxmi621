## Why

目前的 Excel to CSV 工具僅支援單檔選取，且程式標題為寫死的字串。為了提升易用性，使用者希望一次能選取多個 Excel 檔案進行批次轉換；同時為了版本管理與部署識別，程式標題應從外部設定檔讀取，方便日後調整版本號而不需修改程式碼。

## What Changes

- **檔案選取對話框**：從單選（`askopenfilename`）改為多選（`askopenfilenames`），允許使用者一次選取一或多個 `.xlsx`/`.xls` 檔案
- **批次處理**：每個選取的檔案依序處理，各別產生對應的 CSV 輸出，進度標籤顯示目前處理第幾個檔案
- **設定檔**：在專案根目錄新增 `config.ini`（或 `config.yaml`），記錄 `app_title` 等設定值
- **動態標題**：程式啟動時讀取設定檔的 `app_title`，將視窗標題設定為 `"Excel_to_CSV_cxmi226_V002"`

## Capabilities

### New Capabilities
- `multi-file-selection`: 支援在檔案對話框中一次選取多個 Excel 檔案，並逐一批次處理轉換
- `config-based-title`: 從專案目錄的設定檔讀取應用程式標題，啟動時動態設定視窗標題

### Modified Capabilities
- `excel-csv-converter`: 現有的檔案選取與應用程式顯示需求將隨之更新，以反映多檔選取與動態標題的新行為

## Impact

- `main.py`：修改檔案選取邏輯、迴圈處理多檔、讀取設定檔邏輯
- 新增 `config.ini`（專案根目錄）：儲存 `app_title = Excel_to_CSV_cxmi226_V002`
- `readme.md`：更新使用說明，描述多檔選取操作方式與設定檔位置
