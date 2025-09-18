# Kalkulator Durasi Tanggal

Aplikasi desktop sederhana untuk menghitung durasi hari kalender dan hari kerja antara dua tanggal.

![1758168408717](image/README/1758168408717.png)

## 📄 Deskripsi Proyek

Proyek ini adalah sebuah kalkulator yang dibuat dengan Python dan pustaka `Tkinter` serta `tkcalendar`. Tujuan utamanya adalah menyediakan antarmuka yang mudah digunakan untuk menghitung durasi:

* **Durasi Hari Kalender**: Jumlah hari total (termasuk hari libur dan akhir pekan) antara dua tanggal.
* **Durasi Hari Kerja**: Jumlah hari kerja (Senin hingga Jumat) antara dua tanggal.

Aplikasi ini sangat berguna untuk perencanaan proyek, analisis data, atau sekadar kebutuhan pribadi.

## ✨ Fitur Utama

* **Antarmuka Grafis (GUI)**: Dibuat menggunakan `Tkinter` untuk pengalaman pengguna yang intuitif.
* **Pemilih Tanggal**: Menggunakan `tkcalendar` untuk memilih tanggal secara visual, menghindari kesalahan input manual.
* **Perhitungan Akurat**: Menghitung durasi hari kalender dan hari kerja dengan presisi.
* **Ukuran Jendela Tetap**: Jendela aplikasi dirancang agar pas dan tidak dapat diubah ukurannya, menghemat ruang layar.

## 🛠️ Instalasi dan Prasyarat

Untuk menjalankan program ini, Anda harus memiliki **Python 3.x** terinstal di sistem Anda.
Anda juga memerlukan pustaka `tkcalendar` yang dapat diinstal melalui `pip`:

```sh
pip install tkcalendar
```

## 🚀 Cara Menjalankan Aplikasi

Setelah menginstal prasyarat, Anda dapat menjalankan program langsung dari terminal.

1. Buka terminal atau Command Prompt.
2. Arahkan ke direktori tempat file `app.py` (atau nama file kode Anda) berada.
3. Jalankan perintah berikut:

    ```sh
    python app.py
    ```

Aplikasi akan langsung terbuka dan siap digunakan.

## 📦 Mengubah ke File Executable

Untuk kemudahan penggunaan tanpa perlu menginstal Python, Anda dapat mengemas program ini menjadi file `.exe` menggunakan **PyInstaller**.

1. Pastikan PyInstaller sudah terinstal:

    ```sh
    pip install PyInstaller
    ```

2. Jalankan perintah berikut di terminal:

    ```sh
    pyinstaller --onefile --windowed app.py
    ```

      * `--onefile`: Mengemas semua dependensi ke dalam satu file `.exe`.
      * `--windowed`: Mencegah jendela terminal/konsol muncul saat aplikasi dijalankan.

File `.exe` yang sudah jadi akan ditemukan di dalam folder `dist` di direktori proyek Anda.

## ✍️ Kontribusi

Jika Anda memiliki ide atau ingin meningkatkan fungsionalitas program ini, silakan ajukan **Pull Request** atau buka **Issue** di repositori ini.
