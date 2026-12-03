from datetime import datetime
import random
import string
from database import get_product, save_product, transaksi_get, transaksi_save
from product import tampilkan_product

def generate_id_transaksi(transactions):
    id_terpakai = {trx["id_transaksi"] for trx in transactions}
    while True:
        angka = "".join(random.choices(string.digits, k=4))
        id_baru = f"TRX-{angka}"
        if id_baru not in id_terpakai:
            return id_baru


def cari_produk(products, kode):
    for item in products:
        if item["kode"].upper() == kode.upper():
            return item
    return None

def buat_transaksi():
    products = get_product()
    if not products:
        print("\nBelum ada produk yang tersedia untuk dijual!")
        return

    keranjang = []
    print("\n--- TRANSAKSI PENJUALAN BARU ---")
    print("Ketik 'SELESAI' pada kode produk jika sudah selesai memilih barang.")

    while True:
        tampilkan_product(products)
        kode = input("\nMasukkan Kode Produk: ").strip().upper()
        if kode == "SELESAI":
            break

        produk = cari_produk(products, kode)
        if not produk:
            print(f"Produk dengan kode '{kode}' tidak ditemukan!")
            continue

        # Cek total barang di keranjang agar tidak melebihi stok
        qty_di_keranjang = sum(item["qty"] for item in keranjang if item["kode"] == produk["kode"])
        sisa_stok = produk["stock"] - qty_di_keranjang

        if sisa_stok <= 0:
            print(f"Stok '{produk['nama']}' habis atau sudah masuk semua ke keranjang!")
            continue

        print(f"Produk: {produk['nama']} | Harga: Rp{produk['harga']:,} | Tersedia: {sisa_stok}")
        try:
            qty = int(input("Jumlah beli: "))
            if qty <= 0:
                print("Jumlah beli harus lebih dari 0!")
                continue
            if qty > sisa_stok:
                print(f"Stok tidak mencukupi! Maksimal pembelian: {sisa_stok}")
                continue
        except ValueError:
            print("Jumlah beli harus berupa angka!")
            continue

        # Gabungkan jika produk yang sama sudah ada di keranjang
        item_keranjang = next((item for item in keranjang if item["kode"] == produk["kode"]), None)
        if item_keranjang:
            item_keranjang["qty"] += qty
            item_keranjang["subtotal"] = item_keranjang["qty"] * produk["harga"]
        else:
            keranjang.append({
                "kode": produk["kode"],
                "nama": produk["nama"],
                "harga": produk["harga"],
                "qty": qty,
                "subtotal": produk["harga"] * qty
            })

        print(f"'{produk['nama']}' x{qty} ditambahkan ke keranjang.")

    if not keranjang:
        print("Transaksi dibatalkan karena keranjang kosong.")
        return

    # Hitung total & proses pembayaran
    total_bayar = sum(item["subtotal"] for item in keranjang)
    print("\n--- RINGKASAN BELANJA ---")
    for item in keranjang:
        print(f"- {item['nama']} ({item['qty']} x Rp{item['harga']:,}) = Rp{item['subtotal']:,}")
    print(f"TOTAL BAYAR : Rp{total_bayar:,}")

    while True:
        try:
            uang_bayar = int(input("Uang Diterima: Rp"))
            if uang_bayar < total_bayar:
                print(f"Uang kurang Rp{total_bayar - uang_bayar:,}!")
                continue
            break
        except ValueError:
            print("Input nominal harus berupa angka!")

    kembalian = uang_bayar - total_bayar

    # Kurangi stok produk dan simpan ke product.json
    for item in keranjang:
        produk = cari_produk(products, item["kode"])
        if produk:
            produk["stock"] -= item["qty"]
    save_product(products)

    # Simpan riwayat transaksi ke transaksi.json
    transactions = transaksi_get()
    id_trx = generate_id_transaksi(transactions)
    waktu = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    transaksi_baru = {
        "id_transaksi": id_trx,
        "tanggal": waktu,
        "items": keranjang,
        "total": total_bayar,
        "bayar": uang_bayar,
        "kembalian": kembalian
    }

    transactions.append(transaksi_baru)
    transaksi_save(transactions)

    # Cetak struk
    print("\n============= STRUK PEMBAYARAN =============")
    print(f"ID Transaksi : {id_trx}")
    print(f"Tanggal      : {waktu}")
    print("-" * 44)
    for item in keranjang:
        print(f"{item['nama']:<20} x{item['qty']:<3} Rp{item['subtotal']:>10,}")
    print("-" * 44)
    print(f"Total        : Rp{total_bayar:,}")
    print(f"Tunai        : Rp{uang_bayar:,}")
    print(f"Kembalian    : Rp{kembalian:,}")
    print("============================================")
    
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

