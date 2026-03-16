import tkinter as tk
from tkinter import filedialog, messagebox, ttk
import pandas as pd
from pathlib import Path
import threading
import configparser
import os
import sys

# ── 設定檔讀取 ────────────────────────────────────────────────────────────────

def load_app_title() -> str:
    """
    從同目錄下的 config.ini 讀取 [app] title。
    若檔案不存在或缺少 key，回傳預設值並印出警告。
    """
    if getattr(sys, 'frozen', False):
        # 封裝後的執行檔環境：取得 .exe 所在的目錄
        base_path = Path(sys.executable).parent
    else:
        # 開發用的腳本環境
        base_path = Path(__file__).parent

    config_path = base_path / "config.ini"
    default_title = "Excel to CSV"

    if not config_path.exists():
        # 同時檢查腳本所在路徑（多重防護）
        script_path = Path(__file__).parent / "config.ini"
        if script_path.exists():
            config_path = script_path
        else:
            print(f"[WARNING] config.ini not found at {config_path}. Using default title.")
            return default_title

    config = configparser.ConfigParser()
    try:
        config.read(config_path, encoding="utf-8")
        title = config.get("app", "title")
        return title
    except (configparser.NoSectionError, configparser.NoOptionError) as e:
        print(f"[WARNING] config.ini is missing [app] title ({e}). Using default title.")
        return default_title

# ── 檔案選取 ──────────────────────────────────────────────────────────────────

def select_file():
    """
    開啟多選檔案對話框，選擇一或多個 .xlsx / .xls 檔案。
    """
    file_paths = filedialog.askopenfilenames(
        title="選擇 Excel 檔案（可多選）",
        filetypes=(("Excel files", "*.xlsx;*.xls"), ("All files", "*.*"))
    )
    if file_paths:
        app_state['file_paths'] = list(file_paths)
        count = len(file_paths)
        if count == 1:
            file_label.config(text=f"選擇的路徑: {file_paths[0]}")
        else:
            file_label.config(text=f"已選 {count} 個檔案: " + ", ".join(Path(p).name for p in file_paths))
        progress_label.config(text="處理進度: 準備就緒")
        result_text.config(state=tk.NORMAL)
        result_text.delete("1.0", tk.END)
        result_text.insert(tk.END, "處理結果: ")
        result_text.config(state=tk.DISABLED)

# ── 核心：處理單一 Excel 檔案 ─────────────────────────────────────────────────

def _process_single_file(file_path: str) -> tuple:
    """
    處理單一 Excel 檔案，萃取所有工作表的 CSN 欄位並輸出 CSV。
    回傳 (success_count, failed_sheets) tuple。
    """
    sheets_dict = pd.read_excel(file_path, sheet_name=None, header=None)

    total_sheets = len(sheets_dict)
    success_count = 0
    failed_sheets = []

    base_path = Path(file_path)
    base_name = base_path.stem
    dir_name = base_path.parent

    for index, (sheet_name, df) in enumerate(sheets_dict.items(), start=1):
        # 更新子進度（由呼叫方負責更新 progress_label，此處只做資料處理）

        if df.shape[0] < 2 or df.shape[1] < 4:
            failed_sheets.append(f"{sheet_name} (資料不完整)")
            continue

        header_val = str(df.iloc[0, 3]).strip()
        if header_val != "CSN":
            failed_sheets.append(f"{sheet_name} (D欄標題非CSN)")
            continue

        csn_data = df.iloc[1:, 3]

        if total_sheets == 1:
            csv_filename = f"{base_name}.csv"
        else:
            csv_filename = f"{base_name}_{index}.csv"

        csv_path = dir_name / csv_filename
        csn_data.to_csv(csv_path, index=False, header=False, encoding="utf-8")
        success_count += 1

    return success_count, failed_sheets

# ── 批次處理執行緒 ────────────────────────────────────────────────────────────

def process_excel_thread():
    """
    在新執行緒中依序處理所有已選取的 Excel 檔案，並更新進度與結果標籤。
    """
    file_paths = app_state.get('file_paths')
    if not file_paths:
        messagebox.showwarning("警告", "請先選擇一或多個 Excel 檔案！")
        return

    start_btn.config(state=tk.DISABLED)
    total_files = len(file_paths)
    all_success = 0
    all_failed = []

    for n, fp in enumerate(file_paths, start=1):
        fname = Path(fp).name
        progress_label.config(text=f"處理中：{fname} ({n}/{total_files})")
        root.update()

        try:
            success, failed = _process_single_file(fp)
            all_success += success
            if failed:
                all_failed.extend([f"[{fname}] {s}" for s in failed])
        except Exception as e:
            all_failed.append(f"[{fname}] 讀取失敗：{str(e)}")

    progress_label.config(text="處理進度: 處理完成")
    result_text.config(state=tk.NORMAL)
    result_text.delete("1.0", tk.END)
    result_text.insert(tk.END, f"處理結果: {total_files} 個檔案處理完畢，共產出 {all_success} 個 CSV。")
    if all_failed:
        result_text.insert(tk.END, "\n跳過：" + "；".join(all_failed))
    result_text.see(tk.END)
    result_text.config(state=tk.DISABLED)
    messagebox.showinfo("完成", f"處理完畢！成功寫出 {all_success} 個 CSV 檔案。")

    start_btn.config(state=tk.NORMAL)


def process_excel():
    """
    開始處理按鈕的進入點，開啟新執行緒執行。
    """
    threading.Thread(target=process_excel_thread, daemon=True).start()


def exit_app():
    """
    結束並關閉程式。
    """
    root.destroy()

# ── 全域狀態 ──────────────────────────────────────────────────────────────────
app_state = {'file_paths': []}

# ── 建立主視窗 ────────────────────────────────────────────────────────────────
root = tk.Tk()
root.title(load_app_title())
root.geometry("800x600")
root.configure(bg="#ADD8E6")

style = ttk.Style()
if 'clam' in style.theme_names():
    style.theme_use('clam')

style.configure("TButton", padding=10, font=("微軟正黑體", 12))
style.configure("TLabel", background="#ADD8E6", font=("微軟正黑體", 12))

frame = tk.Frame(root, bg="#ADD8E6")
frame.pack(expand=True, fill="both", padx=50, pady=20)

# 檔案選擇按鈕
select_btn = ttk.Button(frame, text="選擇檔案（可多選）", command=select_file)
select_btn.pack(pady=10, fill="x")

# 顯示檔案路徑標籤
file_label = ttk.Label(frame, text="選擇的路徑: 尚未選擇", wraplength=700)
file_label.pack(pady=10)

# 開始處理按鈕
start_btn = ttk.Button(frame, text="開始處理", command=process_excel)
start_btn.pack(pady=10, fill="x")

# 顯示處理進度標籤
progress_label = ttk.Label(frame, text="處理進度: 尚未開始")
progress_label.pack(pady=10)

# 顯示處理結果區塊（含捲軸）
result_frame = tk.Frame(frame, bg="#ADD8E6")
result_frame.pack(pady=5, fill="both", expand=True)

scrollbar = ttk.Scrollbar(result_frame, orient="vertical")
scrollbar.pack(side="right", fill="y")

result_text = tk.Text(result_frame, height=8, font=("微軟正黑體", 12), wrap="word", yscrollcommand=scrollbar.set)
result_text.pack(side="left", fill="both", expand=True)

scrollbar.config(command=result_text.yview)

result_text.insert(tk.END, "處理結果: ")
result_text.config(state=tk.DISABLED)

# 結束按鈕
exit_btn = ttk.Button(frame, text="結束程式", command=exit_app)
exit_btn.pack(pady=20, fill="x", side="bottom")

if __name__ == "__main__":
    root.mainloop()
