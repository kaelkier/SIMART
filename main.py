import product as produckManagement
import sales_management
import report_system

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
            produckManagement.menu_produk()
        elif pilihan == 2:
            sales_management.menu()
        elif pilihan == 3:
            report_system.menu_report()
        elif pilihan == 4:
            print("Terima kasih! Program ditutup.")
            break
        else:
            print("Pilihan tidak valid, silakan coba lagi!")

main()