## Context

此工具為 Excel to CSV 的 tkinter 桌面應用程式（`main.py`），目前已支援 `.xlsx`/`.xls` 轉換與多工作表處理。現有限制：
1. 每次只能選取單一 Excel 檔案
2. 視窗標題固定寫死為 `"Excel to CSV"`

本次設計目標是在最小侵入性的前提下同時解決這兩個問題。

## Goals / Non-Goals

**Goals:**
- 讓使用者可在一次檔案對話框操作中選取多個 `.xlsx`/`.xls` 檔案
- 批次依序處理每個選取的檔案，並回報逐檔進度
- 新增 `config.ini` 設定檔（`[app]` section，`title` 鍵），啟動時讀取並設定視窗標題
- 初始設定值：`title = Excel_to_CSV_cxmi226_V002`

**Non-Goals:**
- 不支援拖放檔案
- 不支援並行/多執行緒同時處理多個檔案
- 不調整 CSV 輸出欄位或格式
- 不增加設定檔 GUI 介面

## Decisions

**1. 設定檔格式：使用 `config.ini`（INI 格式）**
- 理由：Python 內建 `configparser` 模組，無需額外相依；格式直覺易讀，適合非工程師使用者手動編輯
- 替代方案：YAML（需加裝 pyyaml）、JSON（格式對使用者較不友善）→ 排除

**2. 多檔選取：改用 `filedialog.askopenfilenames`**
- 回傳值為 tuple，可直接迭代；若使用者取消則回傳空 tuple，程式不需額外判斷型別
- 替代方案：新增「加入檔案」按鈕與清單元件 → 複雜度過高，本次不做

**3. 進度顯示：複用現有 progress_label**
- 多檔時顯示 `"處理中：{filename} ({n}/{total})"`，完成後顯示彙總結果
- 取消另建 log 視窗，保持 UI 簡潔

**4. 設定檔遺失處理**
- 若 `config.ini` 不存在或讀取失敗，程式 fallback 使用預設標題 `"Excel to CSV"`，並在 console 印出警告，不中斷程式啟動

## Risks / Trade-offs

- [Risk] 使用者選取大量大型檔案時 UI 會凍結（tkinter 單執行緒限制）  
  → Mitigation: 本次規格不包含多執行緒，README 加入說明；未來可改用 `threading` 或 `asyncio`
- [Risk] `config.ini` 若被誤刪，標題 fallback 為舊值，使用者可能不知道  
  → Mitigation: 程式啟動時在 terminal 輸出提示訊息
