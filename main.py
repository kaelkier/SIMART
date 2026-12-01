
def main():
    while True:
        print("\n===========================================")
        print("   SISTEM KASIR & PENGADAAN STOK TOKO")
        print("===========================================")
        print("[1]  Product Management (Stok & Barang)")
        print("[2]  Sales Management (Kasir & Transaksi)")
        print("[3]  Report System (Laporan & CSV)")
        print("[4]  Keluar Program")
        print("===========================================")

        try:
            pilihan = int(input("Pilih menu utama: "))
        except ValueError:
            print("Input harus berupa angka!")
            continue

        if pilihan == 1:
            # ini untuk function produk management! 
            # perlu modul dari azam
            pass
        elif pilihan == 2:
            # ini untuk function sales management!
            # perlu modul dari paris
            pass
        elif pilihan == 3:
            # ini untuk function report system!
            # perlu bagian fino
            pass
        elif pilihan == 4:
            print("Terima kasih! Program ditutup.")
            break
        else:
            print("Pilihan tidak valid, silakan coba lagi!")