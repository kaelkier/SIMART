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
            # Fungsi untuk transaksi
            buat_transaksi()
        elif pilihan == 2:
            print("Keluar dari Sales management")
            break
        else:
            print("Input tidak valid")

#fungsi transaksi
def buat_transaksi():
    keranjang = {}
    while True:
        print("===========================================")
        print("SUBMENU TRANSAKSI".center(43))
        print("===========================================")
        print("[1] Tambah Transaksi")
        print("[2] selesai transaksi")
        print("===========================================")

        try:
            pilihan = int(input("pilih menu transaksi: "))
        except ValueError:
            print("input harus berupa angka!")
            continue

        if pilihan == 1:
            print("===============TAMBAH BARANG==============")
            kode_produk = input("masukan kode produk: ").upper()
            nama_produk = input("masukan nama produk: ")
            harga = int(input("masukan harga produk: "))
            jumlah = int(input("masukan jumlah produk: "))

            subtotal = harga * jumlah
            if kode_produk in keranjang:
                keranjang[kode_produk]["jumlah"] += jumlah
                keranjang[kode_produk]["subtotal"] += subtotal
            else:
                keranjang[kode_produk] = {
                    "nama_produk": nama_produk,
                    "harga": harga,
                    "jumlah": jumlah,
                    "subtotal": subtotal
                }

            print("==========================================")
            print("kode produk:", kode_produk)
            print("nama produk:", nama_produk)
            print("harga:", harga)
            print("jumlah:", jumlah)
            print("subtotal:", subtotal)

        elif pilihan == 2:
            print("===============KERANJANG BELANJA==============")
            total_belanja = 0
            for code, data in keranjang.items():
                print("kode produk :", code)
                print("nama produk : ", data["nama_produk"])
                print("harga       : ", data["harga"])
                print("jumlah      : ", data["jumlah"])
                print("subtotal    : ", data["subtotal"])
                print("==========================================")
                total_belanja += data["subtotal"]

            print("total belanja :", total_belanja)

            while True:
                try:
                    uang_bayar = int(input("masukan uang bayar: "))
                    if uang_bayar >= total_belanja:
                        kembalian = uang_bayar - total_belanja
                        print("uang pebayaran :", uang_bayar)
                        print("kembalian      :", kembalian)

                        print("==========================================")
                        print("              STRUK BELANJA               ")
                        print("==========================================")

                        for code,data in keranjang.items():
                            print(data["nama_produk"], "x", data["jumlah"])
                            print("subtotal :", data["subtotal"])

                        print("==========================================")
                        print("total belanja :", total_belanja)
                        print("uang bayar    :", uang_bayar)
                        print("kembalian     :", kembalian)
                        print("==========================================")
                        print("Terima kasih telah berbelanja di toko kami!")
                        print("==========================================")
                        
                        break
           
                    else:
                       print("uang tidak cukup")

                except ValueError:
                    print("input harus berupa angka!")

            print("transaksi selesai")
            break
buat_transaksi()



     