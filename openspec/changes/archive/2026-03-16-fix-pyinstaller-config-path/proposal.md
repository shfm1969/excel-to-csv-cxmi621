## Why

原本 `load_app_title` 僅使用 `Path(__file__)` 來定位 `config.ini`。當程式透過 PyInstaller 封裝為單一目錄的 `.exe` 時，`__file__` 會指向暫存目錄或隱含路徑，而非使用者看到的 `.exe` 同級目錄，導致讀取不到外部設定檔。

## What Changes

- **路徑偵測**：修改 `main.py` 讀取邏輯，加入 `sys.frozen` 判斷。
- **動態定位**：在封裝環境下改用 `sys.executable` 取得執行檔路徑。
- **相容性**：確保在開發環境與封裝環境下均能正確尋找到 `config.ini`。
- **打包指令建議**：在封裝指令中加入 `--add-data` 以確保設定檔被包含在輸出目錄中。

## Capabilities

### New Capabilities
- `frozen-environment-support`: 支援在封裝後的二進位執行檔環境中正確定位外部資源檔案。

### Modified Capabilities
- `config-based-title`: 修正此功能在封裝環境下的讀取規約。

## Impact

- `main.py`: 引入 `sys` 並更新 `load_app_title` 路徑邏輯。
- `readme.md`: 建議更新封裝指令。
