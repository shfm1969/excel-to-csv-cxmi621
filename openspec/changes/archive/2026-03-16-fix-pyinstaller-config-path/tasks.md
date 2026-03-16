## 1. 程式碼修改 (已完成)

- [x] 1.1 在 `main.py` 引入 `sys` 模組
- [x] 1.2 修改 `load_app_title` 加入 `sys.frozen` 判斷邏輯
- [x] 1.3 測試開發環境下讀取正常

## 2. 封裝驗證 (已完成)

- [x] 2.1 使用 `uv run pyinstaller --add-data "config.ini;." ...` 重新打包
- [x] 2.2 點擊 `dist` 目錄下的 `.exe` 確認視窗標題正確讀取 `config.ini`
- [x] 2.3 嘗試修改外部 `config.ini` 確認標題會隨之改變
