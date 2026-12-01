import pandas as pd
produk = {
    "NO": [1,2,3,4],
    "KODE": ["P001", "P002", "P003", "P004"],
    "NAMA BARANG": ["Indomie", "Aqua", "Roti", "Susu"],
    "HARGA": [3000, 5000, 7000, 10000]
    
}

data_produk = pd.DataFrame(produk)

def menu():
    while True:
        print("===========================================")
        print("SUBMENU SALES MANAGEMENT".center(43))
        print("===========================================")
        print("1. Transaksi")
        print("2. Keluar")
        print("===========================================")

        try:
            pilihan = int(input("Pilih menu utama: "))
        except ValueError:
            print("Input harus berupa angka!")
            continue

        if pilihan == 1:
            print("===========================================")
            print("Daftar Produk".center(43))
            print("===========================================")
            print(data_produk.to_string(index=False))
            print("===========================================")

            total = 0

            while True:
                kode = input("Input Kode Produk :")
                if kode == "P001":
                    nama = "Indomie"
                    harga = 3000
                elif kode == "P002":
                    nama = "Aqua"
                    harga = 5000
                elif pilihan == "P003":
                    nama = "Roti"
                    harga = 7000
                elif pilihan == "P004":
                    nama = "Susu"
                    harga = 10000
                else:
                    print("Kode Produk Tidak Valid!")
                    continue

                jumlah = int(input("Masukan Jumlah Beli :"))
                subtotal = harga * jumlah

                print("Nama Produk  :",nama)
                print("Harga        : Rp.",harga)
                print("Jumlah beli  :",jumlah)
                print("Subtotal     : Rp.",subtotal)

                total = total + subtotal

                selesai = input("Ketik benar jika sudah sesuai :")

                if selesai == "benar":
                    break

            print("="*44)  
            print("TOTAL BELANJA".center(43))
            print("="*44)
            print("Total belanja :",total)

            bayar = int(input("Masukan Uang bayar :"))
                
            kembalian = bayar - total

            print("="*44)
            print("STRUK BELANJA".center(43))
            print("="*44)
            print("Total belanja :",total)
            print("Uang bayar : Rp.",bayar)
            print("Kembalian : Rp.",kembalian)
            print("="*44)
            print("Terima kasih telah berbelanja!".center(43))
            print("="*44)
            break

        elif pilihan == 2:
            print("Keluar dari Sales management")
            break

        else:
            print("Submenu tidak valid")