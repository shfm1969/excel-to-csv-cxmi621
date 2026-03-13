# Excel to CSV (CXMI621)

這是一個以 Python (Tkinter + Pandas) 撰寫的桌面應用程式，可以將 `.xlsx` 或 `.xls` 格式的 Excel 檔案中特定的資料（工作表中第一列 D 欄標題為 "CSN" 的資料）轉出為 `.csv` 檔案。

## 系統需求
- 作業系統：Windows 平台
- 環境：Python 3 (本專案採用 `uv` 進行虛擬環境依賴套件管理)

## 功能介紹
1. **選擇檔案**：點擊「選擇檔案」按鈕可開啟對話框，選擇要處理的 `.xlsx` 或 `.xls` 檔案。
2. **處理多個工作表**：程式會自動讀取該 Excel 檔案中所有的工作表（Sheets），並針對每個工作表：
   - 確認第一列 (Row 1) 的 D 欄 (Column D) 是否為 "CSN"。
   - 若符合條件，則將該工作表從第二列 (Row 2) 開始的 D 欄資料取出，並寫出成 CSV 檔。
   - 產出的 CSV 檔會存放於原 Excel 檔案相同的目錄，檔名格式為 `原檔名_工作表編號.csv`（例如 `aa01_1.csv`, `aa01_2.csv`）。
3. **介面回饋**：處理期間會即時更新「處理進度」，完成後在「處理結果」欄位顯示成功輸出的檔案數量，以及因為格式不符被跳過的工作表。

## 執行方式 (開發環境)
在已確保您安裝好套件 (見 `pyproject.toml`) 的狀況下，您可以直接執行：
```powershell
uv run main.py
```

## 打包成執行檔 (.exe)
此專案支援使用 PyInstaller 將程式打包為獨立的 `.exe` 執行檔，以方便沒有 Python 環境的使用者執行。

請在虛擬環境的終端機執行：
```powershell
uv add --dev pyinstaller
uv run pyinstaller --noconfirm --onedir --windowed --name "Excel_to_CSV_cxmi621" main.py
```
- `--windowed` 參數確保執行時不會開啟黑色的命令字元視窗。
- 打包完成後，可以在 `dist/Excel_to_CSV_cxmi621/` 目錄中找到 `Excel_to_CSV_cxmi621.exe` 執行檔。
