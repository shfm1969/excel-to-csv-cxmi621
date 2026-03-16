## 1. 設定檔建立

- [x] 1.1 在專案根目錄新增 `config.ini`，包含 `[app]` section 與 `title = Excel_to_CSV_cxmi226_V002`
- [x] 1.2 確認 `config.ini` 已加入版控（不在 `.gitignore` 中排除）

## 2. 設定檔讀取邏輯（main.py）

- [x] 2.1 在 `main.py` 頂部引入 `configparser` 與 `os`
- [x] 2.2 撰寫 `load_app_title()` 函式：讀取同目錄下 `config.ini`，回傳 app title 字串；若檔案不存在或缺少 key，回傳預設值 `"Excel to CSV"` 並印出警告
- [x] 2.3 在建立 `tk.Tk()` 後使用 `root.title(load_app_title())` 動態設定視窗標題

## 3. 多檔選取功能（main.py）

- [x] 3.1 將現有 `filedialog.askopenfilename(...)` 改為 `filedialog.askopenfilenames(...)`
- [x] 3.2 更新路徑標籤顯示邏輯：單檔顯示完整路徑；多檔顯示「已選 N 個檔案」或列出所有路徑
- [x] 3.3 更新「開始處理」按鈕的事件處理函式，改為迭代所有選取的檔案，依序呼叫現有的單檔轉換邏輯

## 4. 批次進度與結果顯示（main.py）

- [x] 4.1 在處理迴圈內每個檔案開始前更新 progress_label：`"處理中：{filename} ({n}/{total})"`
- [x] 4.2 收集每個檔案的成功/失敗狀態，處理完所有檔案後更新 result_label 顯示彙總結果
- [x] 4.3 若某個檔案發生錯誤（無 CSN 欄位等），繼續處理下一個並記錄到失敗清單

## 5. 文件更新

- [x] 5.1 更新 `readme.md`：說明多檔選取的操作方式
- [x] 5.2 更新 `readme.md`：說明 `config.ini` 的位置與可設定的欄位

## 6. 驗證

- [x] 6.1 手動測試：以多個 `.xlsx` 檔案測試批次轉換，確認輸出正確
- [x] 6.2 手動測試：刪除 `config.ini` 後啟動程式，確認 fallback 標題與警告訊息正常顯示
- [x] 6.3 手動測試：修改 `config.ini` 的 `title` 值，確認視窗標題隨之改變
