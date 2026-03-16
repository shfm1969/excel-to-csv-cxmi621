## Context

PyInstaller 會將 Python 環境封裝。當使用 `--onedir` 或 `--onefile` 時，程式內部的 `__file__` 指向位置與實際執行檔所在目錄不同，導致相對路徑失效。

## Goals / Non-Goals

**Goals:**
- 讓 `.exe` 執行時能優先讀取同級目錄下的 `config.ini`。
- 保留開發模式下的路徑讀取行為。

**Non-Goals:**
- 不修改 `config.ini` 的內部結構。

## Decisions

**1. 使用 `sys.frozen` 偵測環境**
- 這是 PyInstaller 官方推薦的偵測方式。
- `getattr(sys, 'frozen', False)` 為真時，表示正在執行封裝後的二進位檔。

**2. 使用 `sys.executable` 定位執行檔**
- 當環境被封裝時，`sys.executable` 會指向 `.exe` 的絕對路徑。
- 透過 `Path(sys.executable).parent` 即可找到與 `.exe` 同目錄的外部檔案。

**3. 多重路徑檢查**
- 為了最大化強健性，若優先路徑找不到，則回歸檢查 `__file__` 目錄，最後才使用預設值。

## Risks / Trade-offs

- [Risk] 不同作業系統下的 `sys.executable` 表現可能略有不同。
  → Mitigation: 在 Windows 環境下此行為穩定，符合本專案需求。
