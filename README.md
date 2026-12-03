# SIMART — Sistem Informasi Manajemen Retail & Transaksi

**SIMART** adalah Program berbasis Command Line Interface (CLI) yang dibangun menggunakan Python untuk membantu operasional toko ritel dalam mengelola inventaris barang, memproses transaksi kasir (*Point of Sale*), serta menghasilkan laporan penjualan dan kondisi stok secara terintegrasi.

---

## Fitur Utama


### 1. Product Management (Pengelolaan Barang & Stok)
* **Generator Kode Produk Unik Otomatis:** Menghasilkan kode acak berformat 2 huruf kapital dan 3 angka (contoh: `GL104`) dengan validasi anti-duplikat.
* **Deteksi Nama Produk Ganda:** Melakukan normalisasi teks (huruf kecil dan spasi berlebih) saat input barang baru untuk mencegah duplikasi produk yang sama dan menawarkan opsi penambahan stok langsung.
* **Operasi CRUD Lengkap:** Menampilkan daftar produk dalam format tabel rapi, menambah produk baru, mengubah data produk secara selektif, dan menghapus produk dengan konfirmasi keamanan.

### 2. Sales Management (Kasir & Transaksi)
* **Keranjang Belanja Multi-Item:** Mendukung pembelian lebih dari satu jenis barang dalam satu transaksi serta menggabungkan kuantitas otomatis jika kode yang sama dimasukkan ulang.
* **Kalkulasi Pembayaran & Struk:** Menghitung total belanja, memvalidasi nominal uang tunai, menghitung kembalian, dan mencetak struk transaksi di terminal.

### 3. Report System (Laporan & Ekspor Data)
* **Ekspor ke CSV:** Mengonversi seluruh detail riwayat transaksi ke dalam file `laporan_penjualan.csv` agar mudah dibuka di Microsoft Excel atau Google Sheets.

---

## Struktur Direktori Proyek

Program dirancang secara modular agar logika data, fitur operasional, dan navigasi utama terpisah dengan rapi:

```text
simart/
├── main.py                  # Titik masuk utama & navigasi menu pusat
├── database.py                  # Manajemen baca/tulis data (JSON)
├── product_management.py    # Modul CRUD produk dan kode unik
├── sales_management.py      # Modul kasir
├── report_system.py         # Modul ringkasan laporan & export CSV
├── transaksi.json           # File penyimpanan hasil transaksi (otomatis dibuat)
├── product.json             # File penyimpanan data produk (otomatis dibuat)
└── README.md                # Dokumentasi proyek
```

---

## Teknologi yang Digunakan

* **Bahasa Pemrograman:** Python 3
* **Library Python:** `json`, `os`, `random`, `string`, `datetime`, `csv`.

---

## Cara Menjalankan Program

1. Pastikan **Python 3** sudah terinstal di perangkat Anda.
2. Buka terminal atau Command Prompt, lalu arahkan ke direktori proyek:
   ```bash
   cd SIMART
   ```
3. Jalankan file utama program:
   ```bash
   python main.py
   ```
4. File `database.json` akan otomatis dibuat pada saat program pertama kali dijalankan jika belum tersedia.
