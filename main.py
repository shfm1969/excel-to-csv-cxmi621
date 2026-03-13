import tkinter as tk
from tkinter import filedialog, messagebox, ttk
import pandas as pd
from pathlib import Path
import threading

def select_file():
    """
    開啟檔案選擇對話框，選擇 .xlsx 或 .xls 檔案
    """
    file_path = filedialog.askopenfilename(
        title="選擇 Excel 檔案",
        filetypes=(("Excel files", "*.xlsx;*.xls"), ("All files", "*.*"))
    )
    if file_path:
        file_label.config(text=f"選擇的路徑: {file_path}")
        app_state['file_path'] = file_path
        progress_label.config(text="處理進度: 準備就緒")
        result_label.config(text="處理結果: ")

def process_excel_thread():
    """
    在新執行緒中執行 Excel 處理以避免凍結 GUI
    """
    file_path = app_state.get('file_path')
    if not file_path:
        messagebox.showwarning("警告", "請先選擇一個 Excel 檔案！")
        return
    
    # 防止重複點擊
    start_btn.config(state=tk.DISABLED)
    progress_label.config(text="處理進度: 讀取檔案中...")
    root.update()

    try:
        # 讀取完整工作簿（包含多個工作表）
        # pandas 會自動以對應引擎讀取 xlsx (openpyxl) 或 xls (xlrd)
        sheets_dict = pd.read_excel(file_path, sheet_name=None, header=None)
        
        total_sheets = len(sheets_dict)
        success_count = 0
        failed_sheets = []

        base_path = Path(file_path)
        base_name = base_path.stem
        dir_name = base_path.parent

        # 遍歷所有工作表
        for index, (sheet_name, df) in enumerate(sheets_dict.items(), start=1):
            progress_label.config(text=f"處理進度: 正在處理工作表 {index}/{total_sheets} ({sheet_name})")
            root.update()

            # 檢查檔案是否足夠大 (至少兩列、四欄; 索引 [:, 3] 是 D 欄)
            if df.shape[0] < 2 or df.shape[1] < 4:
                failed_sheets.append(f"{sheet_name} (資料不完整)")
                continue
            
            # 第一列 (index 0), D 欄 (index 3) 需要為 "CSN"
            header_val = str(df.iloc[0, 3]).strip()
            if header_val != "CSN":
                failed_sheets.append(f"{sheet_name} (D欄標題非CSN)")
                continue
            
            # 取出第二列 (index 1) 起的 D 欄資料
            csn_data = df.iloc[1:, 3]
            
            # 準備輸出的 CSV 檔名
            # 若只有一個工作表，不加編號；多個工作表則加上 _index
            if total_sheets == 1:
                csv_filename = f"{base_name}.csv"
            else:
                csv_filename = f"{base_name}_{index}.csv"
                
            csv_path = dir_name / csv_filename
            
            # 寫出為 CSV 檔案
            # encoding 改為 'utf-8' 以移除 BOM
            csn_data.to_csv(csv_path, index=False, header=False, encoding='utf-8')
            success_count += 1

        # 最終結果更新
        progress_label.config(text="處理進度: 處理完成")
        
        result_text = f"處理結果: {success_count} 個 CSV 檔案已成功產出。"
        if failed_sheets:
            result_text += f"\n跳過的工作表: {', '.join(failed_sheets)}"
            
        result_label.config(text=result_text)
        messagebox.showinfo("完成", f"處理完畢！成功寫出 {success_count} 個檔案。")

    except Exception as e:
        progress_label.config(text="處理進度: 發生錯誤")
        result_label.config(text=f"處理結果: 讀取失敗 ({str(e)})")
        messagebox.showerror("錯誤", f"處理檔案時發生錯誤：\n{str(e)}")
    finally:
        start_btn.config(state=tk.NORMAL)

def process_excel():
    """
    開始處理按鈕的進入點，開啟新執行緒執行
    """
    threading.Thread(target=process_excel_thread, daemon=True).start()

def exit_app():
    """
    結束並關閉程式
    """
    root.destroy()

# 全域狀態
app_state = {'file_path': None}

# 建立主視窗
root = tk.Tk()
root.title("Excel to CSV")
root.geometry("800x600")
root.configure(bg="#ADD8E6") # 淺藍色背景

# 設定套件樣式建立圓角或現代化外觀 (使用 ttk)
style = ttk.Style()
# 如果可用的主題中有提供比較現代的外觀，可在此設定，例如 'clam'
if 'clam' in style.theme_names():
    style.theme_use('clam')

style.configure("TButton", padding=10, font=("微軟正黑體", 12))
style.configure("TLabel", background="#ADD8E6", font=("微軟正黑體", 12))

# 版面配置
frame = tk.Frame(root, bg="#ADD8E6")
frame.pack(expand=True, fill="both", padx=50, pady=50)

# 檔案選擇按鈕
select_btn = ttk.Button(frame, text="選擇檔案", command=select_file)
select_btn.pack(pady=10, fill="x")

# 顯示檔案路徑標籤
file_label = ttk.Label(frame, text="選擇的路徑: 尚未選擇", wraplength=700)
file_label.pack(pady=10)

# 開始處理按鈕
start_btn = ttk.Button(frame, text="開始處理", command=process_excel)
start_btn.pack(pady=20, fill="x")

# 顯示處理進度標籤
progress_label = ttk.Label(frame, text="處理進度: 尚未開始")
progress_label.pack(pady=10)

# 顯示處理結果標籤
result_label = ttk.Label(frame, text="處理結果: ")
result_label.pack(pady=10)

# 結束按鈕
exit_btn = ttk.Button(frame, text="結束程式", command=exit_app)
exit_btn.pack(pady=30, fill="x", side="bottom")

if __name__ == "__main__":
    root.mainloop()
