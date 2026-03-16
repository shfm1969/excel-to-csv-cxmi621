# Excel to CSV (CXMI621)

這是一個以 Python (Tkinter + Pandas) 撰寫的桌面應用程式，可以將 `.xlsx` 或 `.xls` 格式的 Excel 檔案中特定的資料（工作表中第一列 D 欄標題為 "CSN" 的資料）轉出為 `.csv` 檔案。

## 系統需求
- 作業系統：Windows 平台
- 環境：Python 3 (本專案採用 `uv` 進行虛擬環境依賴套件管理)

## 功能介紹
1. **選擇檔案（支援多選）**：點擊「選擇檔案（可多選）」按鈕可開啟對話框，按住 `Ctrl` 或 `Shift` 可一次選取多個 `.xlsx` 或 `.xls` 檔案。選取單一檔案時顯示完整路徑；選取多個檔案時顯示「已選 N 個檔案」。
2. **批次處理多檔**：點擊「開始處理」後，程式依序處理每個選取的檔案，進度標籤即時顯示 `處理中：檔名 (N/總數)`。若某個檔案發生錯誤，程式會跳過該檔並繼續處理後續檔案。
3. **處理多個工作表**：每個 Excel 檔案中的所有工作表均會自動讀取：
   - 確認第一列 (Row 1) 的 D 欄 (Column D) 是否為 "CSN"。
   - 若符合條件，則將該工作表從第二列 (Row 2) 開始的 D 欄資料取出，並寫出成 CSV 檔。
   - 產出的 CSV 檔存放於原 Excel 檔案相同的目錄，檔名格式為 `原檔名_工作表編號.csv`（例如 `aa01_1.csv`, `aa01_2.csv`）。
4. **介面回饋**：處理完成後，「處理結果」欄位顯示全部檔案總計成功輸出的 CSV 數量，以及跳過的工作表清單。

## 執行方式 (開發環境)
在已確保您安裝好套件 (見 `pyproject.toml`) 的狀況下，您可以直接執行：
```powershell
uv run main.py
```

## 設定檔（config.ini）

程式啟動時會自動讀取專案根目錄下的 `config.ini` 來設定視窗標題：

```ini
[app]
title = Excel_to_CSV_cxmi226_V002
```

- `[app]` section 中的 `title` 鍵值即為視窗標題。
- 若要修改標題，直接編輯 `config.ini` 並重啟程式即可，無需修改程式碼。
- 若 `config.ini` 不存在或設定格式有誤，程式會自動使用預設標題 `"Excel to CSV"`，並在終端機印出警告訊息。

## 打包成執行檔 (.exe)
此專案支援使用 PyInstaller 將程式打包為獨立的 `.exe` 執行檔，以方便沒有 Python 環境的使用者執行。

請在虛擬環境的終端機執行：
```powershell
uv add --dev pyinstaller
uv run pyinstaller --noconfirm --onedir --windowed --add-data "config.ini;." --name "Excel_to_CSV_cxmi621" main.py
```
- `--windowed` 參數確保執行時不會開啟黑色的命令字元視窗。
- `--add-data "config.ini;."` 確保設定檔被包含在輸出目錄中，讓 `.exe` 能讀取到初始標題設定。
- 打包完成後，可以在 `dist/Excel_to_CSV_cxmi621/` 目錄中找到 `Excel_to_CSV_cxmi621.exe` 執行檔。
