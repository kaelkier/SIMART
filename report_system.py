import csv 
from pathlib import Path

from database import transaksi_get

BASE_DIR = Path(__file__).resolve().parent
CSV_FILE = BASE_DIR / "laporan_transaksi.csv"

KOLOM_CVS = [
    "transaksi_id",
    "tanggal",
    "kode produk",
    "nama produk",
    "harga",
    "jumlah",
    "subtotal",
    "total transaksi",
    "pembayaran",
    "kembalian"
]


def ambil_riwayat_transaksi():
    # ambil riwayat transaksi. Mengembalikan list kosong jika belum ada transaksi
    return transaksi_get()


def ubah_ke_baris_csv(riwayat):
    """Mengubah riwayat transaksi menjadi baris CSV: satu baris = satu item produk.
    
    Kolom total, bayar, dan kembalian diulang di setiap item dari transaksi yang sama.
    """
    baris = []
    for trx in riwayat: 
        for item in trx["items"]:
            baris.append([
                trx["transaksi_id"],
                trx["tanggal"],
                item["kode_produk"],
                item["nama_produk"],
                item["harga"],
                item["jumlah"],
                item["subtotal"],
                trx["total_transaksi"],
                trx["pembayaran"],
                trx["kembalian"]
            ])
    return baris

def eksport_csv():
    """Mengekspor riwayat transaksi ke laporan_penjualan.csv.
    
    Mengembalikan True jika berhasil, False jika atau tida ada data.
    """
    riwayat = ambil_riwayat_transaksi()
    if not riwayat:
        print("Belum terdapat data transaksi, tidak ada yang bisa di eksport.")
        return False

    try:
        # Baris disiapkan DULU sebelum file dibuka, supaya jika ada key 
        # salah, file CSV lama tidak ikut terhapus/terkosongkan
        baris = ubah_ke_baris_csv(riwayat)

        # utf-8-sig agar Excel membaca file dengan benar.
        with CSV_FILE.open("w", newline="", encoding="utf-8-sig") as file :
            writer = csv.writer(file)
            writer.writerow(KOLOM_CVS)
            writer.writerows(baris)
    except KeyError as error:
        print(f"Eksport gagal: data transaksi tidak memiliki key {error}.")
        return False
    except TypeError :
        print(f"Eksport gagal: format data tidak seusai. ")
        return False
    except PermissionError:
        print(f"Eksport gagal: {CSV_FILE.name} sedang dibuka di program lain." "" \
        "Tutup file tersebut lalu coba lagi.")
        return False
    except OSError as error:
        print(f"Eksport gagal: {error}")
        return False

    print(f"Eksport berhasil: {len(baris)} baris dari {len(riwayat)} transaksi"
        f"disimpan ke {CSV_FILE.name}.")
    return True


def menu_report():
    """Submenu Report system flowchart: 1. Export CSV, 2. Keluar."""
    while True:
        print("\n=== MENU REPORT ===")
        print("1. Export CSV")
        print("2. Keluar")
        pilihan = input("Pilih menu (1-2): ").strip()

        if pilihan == "1":
            eksport_csv()
        elif pilihan == "2":
            break
        else:
            print("Pilihan tidak valid. Silakan pilih menu 1 atau 2.")



if __name__ == "__main__":
    menu_report()
    


