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
            pass
        elif pilihan == 2:
            print("Keluar dari Sales management")
            break
        else:
            print("Input tidak valid")