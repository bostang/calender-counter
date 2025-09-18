import tkinter as tk
from tkinter import ttk
from datetime import datetime, timedelta
from tkcalendar import DateEntry

def hitung_durasi():
    """
    Fungsi untuk menghitung durasi hari kalender dan hari kerja
    berdasarkan tanggal awal dan tanggal akhir yang dipilih.
    """
    try:
        tanggal_awal = date_awal.get_date()
        tanggal_akhir = date_akhir.get_date()

        if tanggal_akhir < tanggal_awal:
            label_hasil_kalender.config(text="Tanggal akhir tidak boleh lebih awal dari tanggal awal.", fg="red")
            label_hasil_kerja.config(text="", fg="black")
            return

        # Perhitungan durasi hari kalender (tanpa +1)
        durasi_kalender = (tanggal_akhir - tanggal_awal).days
        label_hasil_kalender.config(text=f"Durasi Hari Kalender: {durasi_kalender} hari", fg="green")

        # Perhitungan durasi hari kerja
        jumlah_hari_kerja = 0
        current_date = tanggal_awal
        while current_date < tanggal_akhir:  # Perulangan sampai TANGGAL SEBELUM tanggal akhir
            if current_date.weekday() < 5:
                jumlah_hari_kerja += 1
            current_date += timedelta(days=1)
        
        label_hasil_kerja.config(text=f"Durasi Hari Kerja: {jumlah_hari_kerja} hari", fg="blue")

    except Exception as e:
        label_hasil_kalender.config(text=f"Terjadi kesalahan: {e}", fg="red")
        label_hasil_kerja.config(text="", fg="black")

# Inisialisasi jendela utama Tkinter
root = tk.Tk()
root.title("Kalkulator Durasi Tanggal")
root.geometry("400x250")
root.configure(bg="#f0f0f0")
root.resizable(False, False)

# Membuat frame untuk layout
frame = ttk.Frame(root, padding="15")
frame.pack(expand=True)

label_tanggal_awal = ttk.Label(frame, text="Tanggal Awal:")
label_tanggal_awal.grid(row=0, column=0, pady=5, sticky="w")
date_awal = DateEntry(frame, width=12, background='darkblue', foreground='white', borderwidth=2, locale='en_US', date_pattern='dd-mm-yyyy')
date_awal.grid(row=0, column=1, pady=5)

label_tanggal_akhir = ttk.Label(frame, text="Tanggal Akhir:")
label_tanggal_akhir.grid(row=1, column=0, pady=5, sticky="w")
date_akhir = DateEntry(frame, width=12, background='darkblue', foreground='white', borderwidth=2, locale='en_US', date_pattern='dd-mm-yyyy')
date_akhir.grid(row=1, column=1, pady=5)

button_hitung = ttk.Button(frame, text="Hitung Durasi", command=hitung_durasi)
button_hitung.grid(row=2, column=0, columnspan=2, pady=15)

label_hasil_kalender = tk.Label(frame, text="", font=("Helvetica", 12, "bold"))
label_hasil_kalender.grid(row=3, column=0, columnspan=2, pady=5)

label_hasil_kerja = tk.Label(frame, text="", font=("Helvetica", 12, "bold"))
label_hasil_kerja.grid(row=4, column=0, columnspan=2, pady=5)

root.mainloop()