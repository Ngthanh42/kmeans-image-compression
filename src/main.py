import os
import tkinter as tk
from tkinter import filedialog, messagebox
from compress import compress_image

OUTPUT_DIR = "output"
OUTPUT_FILENAME = "compressed.jpg"


def choose_image():
    path = filedialog.askopenfilename(
        title="Chọn ảnh để nén",
        filetypes=[
            ("Image files", "*.jpg *.jpeg *.png *.bmp *.tiff *.gif"),
            ("All files", "*.*"),
        ],
    )
    if path:
        input_path_var.set(path)
        status_var.set("Ảnh đã chọn: " + os.path.basename(path))


def compress_image_button():
    input_path = input_path_var.get().strip()
    if not input_path:
        messagebox.showerror("Lỗi", "Vui lòng chọn ảnh trước khi nén.")
        return

    if not os.path.isfile(input_path):
        messagebox.showerror("Lỗi", f"Không tìm thấy file: {input_path}")
        return

    try:
        k = int(k_var.get())
        if k <= 0:
            raise ValueError
    except ValueError:
        messagebox.showerror("Lỗi", "Nhập số mẫu (k) phải là số nguyên dương.")
        return

    os.makedirs(OUTPUT_DIR, exist_ok=True)
    output_path = os.path.join(OUTPUT_DIR, OUTPUT_FILENAME)

    try:
        compress_image(input_path, output_path, k)
    except Exception as err:
        messagebox.showerror("Lỗi khi nén ảnh", str(err))
        return

    size_before = os.path.getsize(input_path)
    size_after = os.path.getsize(output_path)
    status_var.set(f"Hoàn thành: {size_before} → {size_after} bytes")
    messagebox.showinfo("Hoàn thành", f"Ảnh nén đã được lưu vào:\n{output_path}")

    if os.name == "nt":
        try:
            os.startfile(output_path)
        except Exception:
            pass


root = tk.Tk()
root.title("K-Means Image Compression")
root.resizable(False, False)

input_path_var = tk.StringVar()
k_var = tk.StringVar(value="8")
status_var = tk.StringVar(value="Chưa chọn ảnh.")

frame = tk.Frame(root, padx=16, pady=16)
frame.pack()

button_choose = tk.Button(frame, text="Tải ảnh lên", width=20, command=choose_image)
button_choose.grid(row=0, column=0, columnspan=2, pady=(0, 10))

label_path = tk.Label(frame, textvariable=input_path_var, wraplength=380, justify="left")
label_path.grid(row=1, column=0, columnspan=2, sticky="w")

label_k = tk.Label(frame, text="Nhập số mẫu (k):")
label_k.grid(row=2, column=0, sticky="e", pady=(10, 0))

entry_k = tk.Entry(frame, textvariable=k_var, width=8)
entry_k.grid(row=2, column=1, sticky="w", pady=(10, 0))

button_compress = tk.Button(frame, text="Nén ảnh", width=20, command=compress_image_button)
button_compress.grid(row=3, column=0, columnspan=2, pady=(12, 10))

label_status = tk.Label(frame, textvariable=status_var, fg="blue", anchor="w", justify="left")
label_status.grid(row=4, column=0, columnspan=2, sticky="w")

root.mainloop()
