from database import get_product,save_product
import random
import string

def buat_banyak_kode(kode_terpakai):
    while True:
        huruf = ''.join(random.choices(string.ascii_uppercase, k=3))
        angka = ''.join(random.choices(string.digits, k=2))
        kode=huruf+angka
        if kode not in kode_terpakai:
         return kode

# Membuat 5 kode unik
def tampilkan_product(product):
   if not product:
      print('database kosong')
      return
   print("\n" + "=" * 75)
    # :<8 artinya rata kiri dengan lebar 8 karakter, :>10 artinya rata kanan lebar 10
   print(f"{'KODE':<8} | {'NAMA PRODUK':<18} | {'STOK':<6} | {'HARGA':<12} ")
   print("-" * 75)
   for item in product:
        kode = item.get("kode", "-")
        nama = item.get("nama", "-")
        stok = item.get("jumlah barang", 0)
        harga = item.get("harga", 0)

        print(f"{kode:<8} | {nama:<18} | {stok:<6} | {harga:<12} |")
      

def tambah_product():
     while True:
      product=get_product()

      kode_terpakai = {item["kode"] for item in product}
      nama_terpakai = {item["nama"].strip().lower() for item in product}
      nama_product=input('masukan nama produk : ').strip()
      try:
       jumlah_product=int(input('masukan jumlah produk : '))
       if jumlah_product<=0:
          print('jumlah produk tidak boleh dibawah 0!')
          break   
      except ValueError:
              print("Input harus berupa angka!")
              continue
      try:
        harga_product=int(input('masukan harga produk : '))
        if harga_product<=0:
           print('harga tidak boleh dibawah 0!')
      except ValueError:
         print('harga harus angka!')

      if nama_product.lower() in nama_terpakai:
         print('gagal memasukan produk',nama_product)
         return
      kode_product=buat_banyak_kode(kode_terpakai)
      product.append({
         "kode":kode_product,
         "nama":nama_product,
         "jumlah barang":jumlah_product,
         "harga":harga_product
         })
      save_product(product)
      print(nama_product,'bisa masuk')
      return product

def edit_product():
   product=get_product()
   tampilkan_product(product)
   if not product:
      return
   kode_edit=input('masukan kode yang ingin di edit : ').strip().upper()
   for item in product:
      if item ["kode"]==kode_edit:
         print('produk ditemukan berikut detailnya',
               '\nkode produknya adalah ',item["kode"],
               '\nnama produknya adalah',item["nama"],
               '\njumlah barang adalah',item["jumlah barang"],
               '\nharga barangnya adalah',item["harga"]
               )
         print('\nmasukan data baru (kosongkan jika tidak ada yang diubah)')
         nama_baru=input('masukan nama produk baru : ').strip()
         jumlah_baru=int(input('masukan jumlah barang baru : ').strip())
         harga_baru=int(input('masukan harga baru : ').strip())
         if nama_baru:
            item["nama"]=nama_baru
         if jumlah_baru:
            item["jumlah barang"]=jumlah_baru
         if harga_baru:
            item["harga"]=harga_baru
         save_product(product)
         print('produk berhasil di ubah')
print('gagal nambahin produk')

def hapus_product():
   product=get_product()
   tampilkan_product(product)
   if not product:
      return
   kode_hapus=input('masukan kode produk yang ingin di hapus : ').strip().upper()
   for item in product:
      if item["kode"] == kode_hapus:
          print('produk ditemukan berikut detailnya',
                '\nkode produknya adalah  :',item["kode"],
                '\nnama produknya adalah  :',item["nama"],
                '\njumlah barang adalah   :',item["jumlah barang"],
                '\nharga barangnya adalah :',item["harga"]
                        )
          konfirmasi=input('apakah anda yakin menghapus [Y/N] : ').upper()
          if konfirmasi=="Y":
             product.remove(item)
             save_product(product)
             print('Produk berhasil dihapus')
          elif konfirmasi=="N":
           print('Batal menghapus produk')
           return
      else:print('Produk tidak ditemukan')
def menu_produk():
   while True:
      print('='*20)
      print('Selamat datang di bagian Produk','\n1.Tambah produk\n2.tampilkan produk\n3.edit produk\n4.hapus produk')
      try:
         panggil=int(input('Pilih opsi [1/2/3/4/5] : '))
      except ValueError:
         print("Input harus berupa angka!")
         continue
      if panggil==1:
         tambah_product()
      elif panggil==2:
         tampilkan_product()
      elif panggil==3:
         edit_product()
      elif panggil==4:
         hapus_product()
      elif panggil==5:
         print('kembali kemenu awal')
         break
         
      else:
         print('gagal masuk anda salah input')   
         