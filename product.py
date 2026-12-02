from database import get_product, save_product
import random
import string

def buat_banyak_kode(kode_terpakai):
    while True:
        huruf = ''.join(random.choices(string.ascii_uppercase, k=2))
        angka = ''.join(random.choices(string.digits, k=3))
        kode = huruf + angka
        if kode not in kode_terpakai:
            return kode

def tampilkan_product(product=None):
    if product is None:
        product = get_product()
    if not product:
        print('Database kosong.')
        return

    print("\n" + "=" * 60)
    print(f"{'KODE':<8} | {'NAMA PRODUK':<18} | {'STOK':<6} | {'HARGA':<12} |")
    print("-" * 60)
    for item in product:
        kode = item.get("kode", "-")
        nama = item.get("nama", "-")
        stok = item.get("stock", 0)
        harga = item.get("harga", 0)
        print(f"{kode:<8} | {nama:<18} | {stok:<6} | {harga:<12} |")
    print("=" * 60)

def tambah_product():
    product = get_product()
    kode_terpakai = {item["kode"] for item in product}
    nama_terpakai = {item["nama"].strip().lower() for item in product}

    while True:
        nama_product = input('Masukkan nama produk : ').strip()
        if not nama_product:
            print('Nama produk tidak boleh kosong!')
            continue
        if nama_product.lower() in nama_terpakai:
            print(f'Gagal memasukkan produk: "{nama_product}" sudah ada.')
            return
        break

    while True:
        try:
            jumlah_product = int(input('Masukkan jumlah produk : '))
            if jumlah_product <= 0:
                print('Jumlah produk harus lebih dari 0!')
                continue
            break
        except ValueError:
            print('Input jumlah harus berupa angka!')

    while True:
        try:
            harga_product = int(input('Masukkan harga produk : '))
            if harga_product <= 0:
                print('Harga produk harus lebih dari 0!')
                continue
            break
        except ValueError:
            print('Input harga harus berupa angka!')

    kode_product = buat_banyak_kode(kode_terpakai)
    product.append({
        "kode": kode_product,
        "nama": nama_product,
        "stock": jumlah_product,
        "harga": harga_product
    })
    save_product(product)
    print(f'Produk "{nama_product}" berhasil ditambahkan dengan kode {kode_product}.')
    return product

def edit_product():
    product = get_product()
    tampilkan_product(product)
    if not product:
        return

    kode_edit = input('Masukkan kode produk yang ingin diedit : ').strip().upper()
    for item in product:
        if item["kode"] == kode_edit:
            print(
                '\nProduk ditemukan, berikut detailnya:',
                f'\nKode produk   : {item["kode"]}',
                f'\nNama produk   : {item["nama"]}',
                f'\nJumlah barang : {item["stock"]}',
                f'\nHarga barang  : {item["harga"]}'
            )
            print('\nMasukkan data baru (kosongkan jika tidak ada yang diubah):')
            nama_baru = input('Masukkan nama produk baru : ').strip()
            jumlah_input = input('Masukkan jumlah barang baru : ').strip()
            harga_input = input('Masukkan harga baru : ').strip()

            if nama_baru:
                nama_lain = {
                    p["nama"].strip().lower()
                    for p in product
                    if p["kode"] != kode_edit
                }
                if nama_baru.lower() in nama_lain:
                    print('Gagal mengubah: nama produk sudah digunakan produk lain.')
                    return
                item["nama"] = nama_baru

            if jumlah_input:
                try:
                    jumlah_baru = int(jumlah_input)
                    if jumlah_baru <= 0:
                        print('Jumlah barang harus lebih dari 0! Perubahan dibatalkan.')
                        return
                    item["jumlah barang"] = jumlah_baru
                except ValueError:
                    print('Input jumlah harus berupa angka! Perubahan dibatalkan.')
                    return

            if harga_input:
                try:
                    harga_baru = int(harga_input)
                    if harga_baru <= 0:
                        print('Harga harus lebih dari 0! Perubahan dibatalkan.')
                        return
                    item["harga"] = harga_baru
                except ValueError:
                    print('Input harga harus berupa angka! Perubahan dibatalkan.')
                    return

            save_product(product)
            print('Produk berhasil diubah.')
            return

    print('Kode produk tidak ditemukan.')

def hapus_product():
    product = get_product()
    tampilkan_product(product)
    if not product:
        return

    kode_hapus = input('Masukkan kode produk yang ingin dihapus : ').strip().upper()
    for item in product:
        if item["kode"] == kode_hapus:
            print(
                '\nProduk ditemukan, berikut detailnya:',
                f'\nKode produk   : {item["kode"]}',
                f'\nNama produk   : {item["nama"]}',
                f'\nJumlah barang : {item["stock"]}',
                f'\nHarga barang  : {item["harga"]}'
            )
            konfirmasi = input('Apakah Anda yakin menghapus? [Y/N] : ').strip().upper()
            if konfirmasi == "Y":
                product.remove(item)
                save_product(product)
                print('Produk berhasil dihapus.')
            else:
                print('Batal menghapus produk.')
            return

    print('Produk tidak ditemukan.')

def menu_produk():
    while True:
        print('\n' + '=' * 30)
        print('Selamat datang di bagian Produk')
        print('1. Tambah produk')
        print('2. Tampilkan produk')
        print('3. Edit produk')
        print('4. Hapus produk')
        print('5. Kembali ke menu awal')
        try:
            panggil = int(input('Pilih opsi [1/2/3/4/5] : '))
        except ValueError:
            print("Input harus berupa angka!")
            continue

        if panggil == 1:
            tambah_product()
        elif panggil == 2:
            tampilkan_product()
        elif panggil == 3:
            edit_product()
        elif panggil == 4:
            hapus_product()
        elif panggil == 5:
            print('Kembali ke menu awal.')
            break
        else:
            print('Gagal masuk, pilihan harus antara 1 sampai 5.')