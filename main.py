import tkinter as tk
from tkinter import filedialog, messagebox
import os


def pilih_file():
    file_path = filedialog.askopenfilename(
        title="Pilih file TXT/CSV",
        filetypes=[("Text/CSV Files", "*.txt *.csv"), ("All Files", "*.*")]
    )
    if file_path:
        entry_file.delete(0, tk.END)
        entry_file.insert(0, file_path)
        baca_file(file_path)


def baca_file(file_path):
    text_area.delete("1.0", tk.END)  # bersihkan textbox dulu
    if not os.path.exists(file_path):
        messagebox.showerror("Error", "File tidak ditemukan!")
        return

    try:
        # coba buka dengan cp932 dulu (Windows Jepang)
        try:
            with open(file_path, 'r', encoding='cp932') as file:
                isi = file.read()
        except UnicodeDecodeError:
            # fallback ke utf-8
            with open(file_path, 'r', encoding='utf-8', errors='replace') as file:
                isi = file.read()

        text_area.insert(tk.END, isi)

    except Exception as e:
        messagebox.showerror("Error", str(e))


# ======== GUI ========
root = tk.Tk()
root.title("Text Reader")
root.geometry("700x500")

# Entry + Browse
frame_top = tk.Frame(root)
frame_top.pack(pady=10, padx=10, fill=tk.X)

tk.Label(frame_top, text="File:").pack(side=tk.LEFT)
entry_file = tk.Entry(frame_top, width=60)
entry_file.pack(side=tk.LEFT, padx=5)
tk.Button(frame_top, text="Browse", command=pilih_file).pack(side=tk.LEFT)

# Text area untuk menampilkan isi file
text_area = tk.Text(root, wrap=tk.NONE)
text_area.pack(padx=10, pady=10, fill=tk.BOTH, expand=True)

# Scrollbar horizontal & vertical
scroll_y = tk.Scrollbar(text_area, orient=tk.VERTICAL, command=text_area.yview)
scroll_y.pack(side=tk.RIGHT, fill=tk.Y)
text_area.config(yscrollcommand=scroll_y.set)

scroll_x = tk.Scrollbar(text_area, orient=tk.HORIZONTAL, command=text_area.xview)
scroll_x.pack(side=tk.BOTTOM, fill=tk.X)
text_area.config(xscrollcommand=scroll_x.set)

root.mainloop()
