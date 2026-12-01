def menu():
    while True:
        print("===========================================")
        print("SUBMENU SALES MANAGEMENT".center(43))
        print("===========================================")
        print("[1] Transaksi")
        print("[2] Keluar")
        print("===========================================")

        try:
            pilihan = int(input("Pilih menu utama: "))
        except ValueError:
            print("Input harus berupa angka!")
            continue

        if pilihan == 1:
            print("===========================================")
            print(" NO  KODE    PRODUK      HARGA")
            print("="*43)
            print("[1]  P001    Indo        Rp.00000")
            print("[2]  P002    jerman      Rp.00000")
            print("[3]  P003    prancis     Rp.00000")
            print("[4]  P004    nigeria     Rp.00000")
            print("===========================================")

            total = 0

            while True:
                kode = input("Input Kode Produk :")
                if kode == "P001":
                    nama = "Indo"
                    harga = 3000
                elif kode == "P002":
                    nama = "jerman"
                    harga = 5000
                elif pilihan == "P003":
                    nama = "prancis"
                    harga = 7000
                elif pilihan == "P004":
                    nama = "nigeria"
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
                print("="*43)

                total = total + subtotal

                selesai = input("Apakah sudah sesuai? (benar/salah) :")


                if selesai == "benar":
                    tambah_produk = input("Tambah Produk lagi? (ya/tidak):")
                    if tambah_produk == "ya":
                        continue

                    else:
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

menu()