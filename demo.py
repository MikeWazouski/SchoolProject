import tkinter as tk
from tkinter import ttk, messagebox, simpledialog, scrolledtext

A = None
B = None
b_vec = None

def input_matrix_popup(n, nama="A"):
    M = []
    for i in range(n):
        row = []
        for j in range(n):
            val = simpledialog.askfloat(
                "Input Matriks",
                f"Masukkan nilai {nama}[{i+1},{j+1}] :"
            )
            if val is None:
                raise ValueError
            row.append(val)
        M.append(row)
    return M

def format_matrix(M):
    return "\n".join("  ".join(f"{x:.2f}" for x in row) for row in M)

def tambah(A, B):
    return [[A[i][j] + B[i][j] for j in range(len(A))] for i in range(len(A))]

def kurang(A, B):
    return [[A[i][j] - B[i][j] for j in range(len(A))] for i in range(len(A))]

def transpose(A):
    return list(map(list, zip(*A)))

def det_2x2(A):
    return A[0][0]*A[1][1] - A[0][1]*A[1][0]

def det_3x3(A):
    return (
        A[0][0]*(A[1][1]*A[2][2]-A[1][2]*A[2][1])
        - A[0][1]*(A[1][0]*A[2][2]-A[1][2]*A[2][0])
        + A[0][2]*(A[1][0]*A[2][1]-A[1][1]*A[2][0])
    )

def invers_2x2(A):
    det = det_2x2(A)
    if det == 0:
        return None
    return [
        [ A[1][1]/det, -A[0][1]/det ],
        [ -A[1][0]/det, A[0][0]/det ]
    ]

def spl_2x2(A, b):
    det = det_2x2(A)
    if det == 0:
        return None
    x = (b[0]*A[1][1] - b[1]*A[0][1]) / det
    y = (A[0][0]*b[1] - A[1][0]*b[0]) / det
    return x, y

def run():
    try:
        hasil_text.config(state="normal")
        hasil_text.delete("1.0", tk.END)

        n = 2 if size_var.get() == "Matriks 2x2" else 3
        menu = menu_var.get()
        op = op_var.get()

        A = input_matrix_popup(n, "A")
        hasil_text.insert(tk.END, "Matriks A:\n")
        hasil_text.insert(tk.END, format_matrix(A) + "\n\n")

        if menu.startswith("1."):
            B = input_matrix_popup(n, "B")
            hasil_text.insert(tk.END, "Matriks B:\n")
            hasil_text.insert(tk.END, format_matrix(B) + "\n\n")

        if menu.startswith("5."):
            b_vec = []
            for i in range(n):
                val = simpledialog.askfloat("Input SPL", f"Masukkan b{i+1}:")
                if val is None:
                    raise ValueError
                b_vec.append(val)
            hasil_text.insert(tk.END, f"Vektor b:\n{b_vec}\n\n")

        hasil_text.insert(tk.END, "HASIL PERHITUNGAN:\n")

        if menu.startswith("1."):
            hasil = tambah(A, B) if op == "Penjumlahan" else kurang(A, B)
            hasil_text.insert(tk.END, format_matrix(hasil))

        elif menu.startswith("2."):
            hasil_text.insert(tk.END, format_matrix(transpose(A)))

        elif menu.startswith("3."):
            if len(A) == 2:
                inv = invers_2x2(A)
                hasil_text.insert(tk.END, "Tidak memiliki invers" if inv is None else format_matrix(inv))
            else:
                hasil_text.insert(tk.END, "Invers hanya tersedia untuk 2x2")

        elif menu.startswith("4."):
            det = det_2x2(A) if len(A) == 2 else det_3x3(A)
            hasil_text.insert(tk.END, f"Determinan = {det}")

        elif menu.startswith("5."):
            if len(A) == 2:
                sol = spl_2x2(A, b_vec)
                hasil_text.insert(tk.END, "Tidak ada solusi unik" if sol is None else f"x = {sol[0]:.2f}\ny = {sol[1]:.2f}")
            else:
                hasil_text.insert(tk.END, "SPL 3x3 belum diimplementasikan")

        hasil_text.insert(tk.END, "\n")
        hasil_text.config(state="disabled")

    except Exception:
        messagebox.showerror("Error", "Input dibatalkan atau data tidak lengkap")

def hitung():
    try:
        hasil_text.config(state="normal")
        menu = menu_var.get()

        if A is None:
            raise ValueError

        hasil_text.insert(tk.END, "HASIL PERHITUNGAN:\n")

        if menu == "1. Penjumlahan dan Pengurangan Matriks":
            hasil = tambah(A, B) if op_var.get() == "Penjumlahan" else kurang(A, B)
            hasil_text.insert(tk.END, format_matrix(hasil))

        elif menu == "2. Matriks Transpose":
            hasil_text.insert(tk.END, format_matrix(transpose(A)))

        elif menu == "3. Matriks Balikan (Invers)":
            inv = invers_2x2(A)
            hasil_text.insert(tk.END, "Tidak memiliki invers" if inv is None else format_matrix(inv))

        elif menu == "4. Determinan":
            det = det_2x2(A) if len(A) == 2 else det_3x3(A)
            hasil_text.insert(tk.END, f"Determinan = {det}")

        elif menu == "5. Sistem Persamaan Linier":
            sol = spl_2x2(A, b_vec)
            hasil_text.insert(tk.END, "Tidak ada solusi unik" if sol is None else f"x = {sol[0]:.2f}\ny = {sol[1]:.2f}")

        hasil_text.insert(tk.END, "\n")
        hasil_text.config(state="disabled")

    except:
        messagebox.showerror("Error", "Silakan input data terlebih dahulu")


root = tk.Tk()
root.title("Program Matriks - Sederhana")
root.geometry("600x500")

menu_var = tk.StringVar(value="1. Penjumlahan dan Pengurangan Matriks")
size_var = tk.StringVar(value="Matriks 2x2")
op_var = tk.StringVar(value="Penjumlahan")

header = ttk.Label(root, text="Perhitungan Matriks", font=("Arial", 14, "bold"))
header.pack(pady=8)

ctrl_frame = ttk.Frame(root, padding=8)
ctrl_frame.pack(fill="x")

ttk.Label(ctrl_frame, text="Operasi:").grid(row=0, column=0, sticky="w")
ttk.Combobox(ctrl_frame, values=[
    "1. Penjumlahan dan Pengurangan Matriks",
    "2. Matriks Transpose",
    "3. Matriks Balikan (Invers)",
    "4. Determinan",
    "5. Sistem Persamaan Linier"
], textvariable=menu_var, state="readonly", width=30).grid(row=0, column=1, padx=6, pady=2)

ttk.Label(ctrl_frame, text="Ukuran:").grid(row=1, column=0, sticky="w")
ttk.Combobox(ctrl_frame, values=["Matriks 2x2", "Matriks 3x3"], textvariable=size_var, state="readonly", width=15).grid(row=1, column=1, sticky="w", padx=6)

op_frame = ttk.Frame(ctrl_frame)
ttk.Label(op_frame, text="Operasi (+/-):").grid(row=0, column=0, sticky="w")
ttk.Combobox(op_frame, values=["Penjumlahan", "Pengurangan"], textvariable=op_var, state="readonly", width=15).grid(row=0, column=1, padx=6)
op_frame.grid(row=2, column=0, columnspan=2, pady=4, sticky="w")

def on_menu_change(*_):
    if menu_var.get().startswith("1."):
        op_frame.grid()
    else:
        op_frame.grid_remove()

menu_var.trace('w', on_menu_change)

run_btn = ttk.Button(root, text="Jalankan", command=run)
run_btn.pack(pady=8)

hasil_text = scrolledtext.ScrolledText(root, height=15, font=("Consolas", 11))
hasil_text.pack(fill="both", padx=10, pady=6, expand=True)
hasil_text.config(state="disabled")

on_menu_change()

root.mainloop()