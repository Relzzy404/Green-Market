import pandas as pd
import os
import uuid
from datetime import datetime

anu = os.system('cls')
def muat_data_pengguna():
    if os.path.exists('data_pengguna.csv'):
        pengguna = pd.read_csv('data_pengguna.csv')
    else:
        pengguna = pd.DataFrame(columns=['id_pengguna', 'nama_pengguna', 'kata_sandi', 'peran'])
    return pengguna

def muat_data_produk():
    if os.path.exists('data_produk.csv'):
        produk = pd.read_csv('data_produk.csv')
    else:
        produk = pd.DataFrame(columns=[
            'id_produk', 
            'nama_produk', 
            'kategori', 
            'harga', 
            'deskripsi', 
            'stok', 
            'id_penjual'
        ])
    return produk

def muat_data_transaksi():
    if os.path.exists('data_transaksi.csv'):
        transaksi = pd.read_csv('data_transaksi.csv')
    else:
        transaksi = pd.DataFrame(columns=[
            'id_transaksi', 
            'id_pembeli', 
            'id_produk', 
            'nama_produk',
            'jumlah', 
            'harga_satuan',
            'total_harga', 
            'metode_pembayaran', 
            'status_pembayaran', 
            'metode_pengiriman', 
            'status_pengiriman', 
            'tanggal_transaksi'
        ])
    return transaksi

def muat_data_ulasan():
    if os.path.exists('data_ulasan.csv'):
        ulasan = pd.read_csv('data_ulasan.csv')
    else:
        ulasan = pd.DataFrame(columns=[
            'id_ulasan', 
            'id_transaksi', 
            'id_pembeli', 
            'nama_pembeli', 
            'id_produk', 
            'nama_produk', 
            'rating', 
            'komentar', 
            'tanggal_ulasan'
        ])
    return ulasan

def muat_data_tawaran():
    if os.path.exists('data_tawaran.csv'):
        tawaran = pd.read_csv('data_tawaran.csv')
    else:
        tawaran = pd.DataFrame(columns=[
            'id_tawaran', 
            'id_pembeli', 
            'nama_pembeli',
            'id_produk', 
            'nama_produk', 
            'harga_asli', 
            'harga_tawaran', 
            'status_tawaran'  
        ])
    return tawaran

def simpan_data_pengguna(pengguna):
    pengguna.to_csv('data_pengguna.csv', index=False)
def simpan_data_produk(produk):
    produk.to_csv('data_produk.csv', index=False)
def simpan_data_transaksi(transaksi):
    transaksi.to_csv('data_transaksi.csv', index=False)
def simpan_data_tawaran(tawaran):
    tawaran.to_csv('data_tawaran.csv', index=False)
def simpan_data_ulasan(ulasan):
    ulasan.to_csv('data_ulasan.csv', index=False)

def registrasi_pengguna(pengguna):
    print("\n=== Registrasi Pengguna Baru ===")

    while True:
        nama_pengguna = input("Masukkan nama pengguna: ").strip()
        if not nama_pengguna:
            print("Nama pengguna tidak boleh kosong!")
        elif not pengguna[pengguna['nama_pengguna'] == nama_pengguna].empty:
            print("Nama pengguna sudah digunakan! Silakan coba nama lain.")
        else:
            break

    while True:
        kata_sandi = input("Masukkan kata sandi: ").strip()
        if len(kata_sandi) < 6:
            print("Kata sandi harus memiliki minimal 6 karakter!")
        else:
            break

    while True:
        peran = input("Masukkan peran (penjual/pembeli): ").strip().lower()
        if peran not in ['penjual', 'pembeli']:
            print("Peran harus 'penjual' atau 'pembeli'.")
        else:
            break

    id_pengguna = len(pengguna) + 1
    pengguna_baru = {
        'id_pengguna': id_pengguna,
        'nama_pengguna': nama_pengguna,
        'kata_sandi': kata_sandi,
        'peran': peran
    }

    pengguna = pd.concat([pengguna, pd.DataFrame([pengguna_baru])], ignore_index=True)
    simpan_data_pengguna(pengguna)
    print("Registrasi berhasil! Silakan login.")
    return pengguna

def login_pengguna(pengguna):
    print("\n=== Login ===")

    while True:
        nama_pengguna = input("Masukkan nama pengguna: ").strip()
        if not nama_pengguna:
            print("Nama pengguna tidak boleh kosong!")
        else:
            break

    while True:
        kata_sandi = input("Masukkan kata sandi: ").strip()
        if not kata_sandi:
            print("Kata sandi tidak boleh kosong!")
        else:
            break

    pengguna_cocok = pengguna[(pengguna['nama_pengguna'] == nama_pengguna) & (pengguna['kata_sandi'] == kata_sandi)]
    if not pengguna_cocok.empty:
        pengguna_login = pengguna_cocok.to_dict('records')[0]
        print(f"Login berhasil! Selamat datang, {nama_pengguna}.")
        return pengguna_login
    else:
        print("Nama pengguna atau kata sandi salah!")
        return None

def tambah_produk(produk, id_penjual):
    print("\n=== Tambah Produk Baru ===")
    
    kategori_list = [
        'Tanaman Pangan', 
        'Hortikultura', 
        'Kehutanan', 
        'Perkebunan'
    ]
    
    print("Kategori Produk:")
    for i, kategori in enumerate(kategori_list, 1):
        print(f"{i}. {kategori}")
    
    while True:
        try:
            pilih_kategori = int(input("Pilih kategori (1-4): "))
            if 1 <= pilih_kategori <= len(kategori_list):
                kategori = kategori_list[pilih_kategori - 1]
                break
            else:
                print("Pilihan kategori tidak valid. Masukkan angka antara 1-4.")
        except ValueError:
            print("Input tidak valid! Harap masukkan angka antara 1-4.")
    
    while True:
        nama_produk = input("Masukkan nama produk: ").strip()
        if len(nama_produk) > 0:
            break
        print("Nama produk tidak boleh kosong!")

    while True:
        try:
            harga = float(input("Masukkan harga produk: "))
            if harga > 0:
                break
            else:
                print("Harga harus lebih besar dari 0.")
        except ValueError:
            print("Input tidak valid! Harap masukkan angka untuk harga.")
    
    deskripsi = input("Masukkan deskripsi produk: ").strip()

    while True:
        try:
            stok = int(input("Masukkan jumlah stok: "))
            if stok >= 0:
                break
            else:
                print("Stok tidak boleh negatif!")
        except ValueError:
            print("Input tidak valid! Harap masukkan angka untuk stok.")
    
    id_produk = len(produk) + 1
    
    produk_baru = {
        'id_produk': id_produk,
        'nama_produk': nama_produk,
        'kategori': kategori,
        'harga': harga,
        'deskripsi': deskripsi,
        'stok': stok,
        'id_penjual': id_penjual
    }
    
    produk = pd.concat([produk, pd.DataFrame([produk_baru])], ignore_index=True)
    simpan_data_produk(produk)
    
    print("Produk berhasil ditambahkan!")
    return produk

def update_produk(produk, id_penjual):
    print("\n=== Update Produk ===")
    
    produk_penjual = produk[produk['id_penjual'] == id_penjual]
    
    if produk_penjual.empty:
        print("Anda belum memiliki produk.")
        return produk

    print(f"{'ID Produk':<15}{'Nama Produk':<30}{'Harga':<15}{'Stok':<10}{'Deskripsi':<30}")
    print("-" * 80)
    for _, produk_detail in produk_penjual.iterrows():
        print(f"{produk_detail['id_produk']:<15}{produk_detail['nama_produk']:<30}{produk_detail['harga']:<15}{produk_detail['stok']:<10}{produk_detail['deskripsi']:<30}")
    
    while True:
        try:
            id_update = int(input("Masukkan ID produk yang akan diupdate: "))
            if id_update not in produk_penjual['id_produk'].values:
                print("ID Produk tidak valid! Harap pilih ID produk milik Anda.")
            else:
                break
        except ValueError:
            print("Input tidak valid! Harap masukkan angka untuk ID produk.")
    
    idx = produk[produk['id_produk'] == id_update].index[0]

    while True:
        print("\nPilih atribut yang ingin diupdate:")
        print("1. Nama Produk")
        print("2. Harga")
        print("3. Deskripsi")
        print("4. Stok")
        
        pilih_update = input("Pilih opsi (1-4): ").strip()
        if pilih_update == '1':
            produk.at[idx, 'nama_produk'] = input("Masukkan nama produk baru: ").strip()
            break
        elif pilih_update == '2':
            while True:
                try:
                    harga = float(input("Masukkan harga baru: "))
                    if harga > 0:
                        produk.at[idx, 'harga'] = harga
                        break
                    else:
                        print("Harga harus lebih besar dari 0.")
                except ValueError:
                    print("Input tidak valid! Harap masukkan angka.")
            break
        elif pilih_update == '3':
            produk.at[idx, 'deskripsi'] = input("Masukkan deskripsi baru: ").strip()
            break
        elif pilih_update == '4':
            while True:
                try:
                    stok = int(input("Masukkan stok baru: "))
                    if stok >= 0:
                        produk.at[idx, 'stok'] = stok
                        break
                    else:
                        print("Stok tidak boleh negatif.")
                except ValueError:
                    print("Input tidak valid! Harap masukkan angka.")
            break
        else:
            print("Pilihan tidak valid! Harap pilih antara 1-4.")

    simpan_data_produk(produk)
    print("Produk berhasil diupdate!")
    return produk

def hapus_produk(produk, id_penjual):
    print("\n=== Hapus Produk ===")
    
    produk_penjual = produk[produk['id_penjual'] == id_penjual]
    
    if produk_penjual.empty:
        print("Anda belum memiliki produk.")
        return produk
    
    print(f"{'ID Produk':<15}{'Nama Produk':<30}{'Harga':<10}{'Stok':<10}{'Deskripsi':<30}")
    print("-" * 90)
    
    for _, produk_detail in produk_penjual.iterrows():
        print(f"{produk_detail['id_produk']:<15}{produk_detail['nama_produk']:<30}{produk_detail['harga']:<10}{produk_detail['stok']:<10}{produk_detail['deskripsi']:<30}")
    
    while True:
        try:
            id_hapus = int(input("\nMasukkan ID produk yang akan dihapus: "))
            
            # Validasi ID Produk yang dimasukkan
            if id_hapus not in produk_penjual['id_produk'].values:
                print("ID Produk tidak valid! Harap pilih ID produk milik Anda.")
            else:
                break
        except ValueError:
            print("Input tidak valid! Harap masukkan angka untuk ID produk.")
    
    produk = produk[produk['id_produk'] != id_hapus]
    
    simpan_data_produk(produk)
    print("Produk berhasil dihapus!")
    return produk

def lihat_produk(produk, id_penjual=None):
    print("\n=== Daftar Produk ===")
    
    # Filter produk berdasarkan id_penjual jika diberikan
    if id_penjual is not None:
        produk = produk[produk['id_penjual'] == id_penjual]

    if produk.empty:
        print("Belum ada produk yang tersedia.")
    else:
        # Menampilkan header tabel
        print(f"{'ID Produk':<15}{'Nama Produk':<30}{'Kategori':<20}{'Harga':<15}{'Stok':<10}{'Deskripsi':<30}")
        print("-" * 120)

        # Menampilkan data produk dengan format string
        for _, produk_detail in produk.iterrows():
            print(f"{produk_detail['id_produk']:<15}{produk_detail['nama_produk']:<30}{produk_detail['kategori']:<20}{produk_detail['harga']:<15}{produk_detail['stok']:<10}{produk_detail['deskripsi']:<30}")

def manajemen_produk(produk, pengguna_saat_ini):
    if pengguna_saat_ini['peran'] != 'penjual':
        print("Maaf, hanya penjual yang dapat mengakses Manajemen Produk.")
        return produk

    while True:
        print("\n=== Manajemen Produk ===")
        print("1. Tambah Produk")
        print("2. Update Produk")
        print("3. Hapus Produk")
        print("4. Lihat Produk")
        print("5. Kembali ke Menu Utama")
        
        pilihan = input("Pilih opsi (1-5): ")
        
        if pilihan == '1':
            produk = tambah_produk(produk, pengguna_saat_ini['id_pengguna'])
        elif pilihan == '2':
            produk = update_produk(produk, pengguna_saat_ini['id_pengguna'])
        elif pilihan == '3':
            produk = hapus_produk(produk, pengguna_saat_ini['id_pengguna'])
        elif pilihan == '4':
            lihat_produk(produk, pengguna_saat_ini['id_pengguna']) 
        elif pilihan == '5':
            break
        else:
            print("Pilihan tidak valid!")
    
    return produk

# Daftar kurir dan metode pembayaran
DAFTAR_KURIR = ['JNE', 'AnterAja']
METODE_PEMBAYARAN = {
    'bank': ['Transfer Mandiri', 'Transfer BCA'],
    'e_wallet': ['GoPay', 'OVO', 'DANA']
}

def tampilkan_produk_tersedia(produk):
    print("\n=== Daftar Produk Tersedia ===")
    
    produk_tersedia = produk[produk['stok'] > 0]
    
    if produk_tersedia.empty:
        print("Tidak ada produk yang tersedia saat ini.")
    else:
        print(f"{'ID Produk':<15}{'Nama Produk':<30}{'Kategori':<20}{'Harga':<15}{'Deskripsi':<15}{'Stok':<10}")
        print("-" * 90) 

        # Menampilkan data produk dengan format harga yang sesuai
        for _, produk_detail in produk_tersedia.iterrows():
            harga = produk_detail['harga']
            if harga.is_integer():  # Jika harga adalah bilangan bulat
                harga = int(harga)
            else:
                harga = f"{harga:.2f}"  # Format dengan dua desimal
            print(f"{produk_detail['id_produk']:<15}{produk_detail['nama_produk']:<30}{produk_detail['kategori']:<20}{harga:<15}{produk_detail['stok']:<10}")

def buat_pesanan(produk, pengguna_saat_ini):
    if pengguna_saat_ini['peran'] != 'pembeli':
        print("Maaf, hanya pembeli yang dapat melakukan pemesanan.")
        return None

    tampilkan_produk_tersedia(produk)
    
    while True:
        try:
            id_produk = int(input("Masukkan ID Produk yang ingin dibeli: "))
            produk_dipilih = produk[produk['id_produk'] == id_produk]
            if produk_dipilih.empty:
                print("Produk tidak ditemukan! Harap masukkan ID yang valid.")
            else:
                break
        except ValueError:
            print("Input tidak valid! Harap masukkan angka untuk ID Produk.")

    # cek apakah pembeli memiliki tawaran yang diterima untuk produk ini
    tawaran = muat_data_tawaran()
    tawaran_diterima = tawaran[
        (tawaran['id_pembeli'] == pengguna_saat_ini['id_pengguna']) & #mengambil tawaran dari pembeli yang sedang login.
        (tawaran['id_produk'] == id_produk) & #hanya tawaran untuk produk tertentu (id_produk) yang sedang dibeli yang akan diproses.
        (tawaran['status_tawaran'] == 'Diterima') # hanya mengambil tawaran yang telah disetujui oleh penjual.
    ]

    if not tawaran_diterima.empty:
        # # Jika ada tawaran yang diterima, ambil harga dari tawaran yang diterima
        harga_satuan = tawaran_diterima['harga_tawaran'].values[0]
        print(f"Harga produk berdasarkan tawaran yang diterima: Rp. {harga_satuan:,.2f}")
    else:
        ## Jika tidak ada tawaran yang diterima, gunakan harga asli dari produk
        harga_satuan = produk_dipilih['harga'].values[0]
        print(f"Harga produk: Rp. {harga_satuan:,.2f}")

    while True:
        try:
            jumlah = int(input("Masukkan jumlah produk yang ingin dibeli: "))
            if jumlah <= 0:
                print("Jumlah harus lebih besar dari 0.")
            elif jumlah > produk_dipilih['stok'].values[0]:
                print("Stok tidak mencukupi!")
            else:
                break
        except ValueError:
            print("Input tidak valid! Harap masukkan angka untuk jumlah.")

    while True:
        try:
            print("\nPilih Kurir:")
            for i, kurir in enumerate(DAFTAR_KURIR, 1):
                print(f"{i}. {kurir}")
            pilih_kurir = int(input("Pilih kurir (1-2): "))
            if 1 <= pilih_kurir <= len(DAFTAR_KURIR):
                metode_pengiriman = DAFTAR_KURIR[pilih_kurir - 1]
                break
            else:
                print("Pilihan kurir tidak valid! Harap pilih antara 1-2.")
        except ValueError:
            print("Input tidak valid! Harap masukkan angka untuk pilihan kurir.")

    while True:
        try:
            print("\nPilih Metode Pembayaran:")
            print("1. Bank")
            print("2. E-Wallet")
            pilih_kategori_pembayaran = int(input("Pilih kategori pembayaran (1-2): "))
            if pilih_kategori_pembayaran == 1:
                print("\nMetode Pembayaran Bank:")
                for i, bank in enumerate(METODE_PEMBAYARAN['bank'], 1):
                    print(f"{i}. {bank}")
                pilih_bank = int(input("Pilih bank (1-2): "))
                if 1 <= pilih_bank <= len(METODE_PEMBAYARAN['bank']):
                    #memastikan bahwa nomor yang dipilih berada dalam jangkauan daftar bank.
                    metode_pembayaran = METODE_PEMBAYARAN['bank'][pilih_bank - 1]
                    break
                else:
                    print("Pilihan bank tidak valid! Harap pilih antara 1-2.")
            elif pilih_kategori_pembayaran == 2:
                print("\nMetode E-Wallet:")
                for i, ewallet in enumerate(METODE_PEMBAYARAN['e_wallet'], 1):
                    print(f"{i}. {ewallet}")
                pilih_ewallet = int(input("Pilih E-Wallet (1-3): "))
                if 1 <= pilih_ewallet <= len(METODE_PEMBAYARAN['e_wallet']):
                    metode_pembayaran = METODE_PEMBAYARAN['e_wallet'][pilih_ewallet - 1]
                    break
                else:
                    print("Pilihan E-Wallet tidak valid! Harap pilih antara 1-3.")
            else:
                print("Kategori pembayaran tidak valid! Harap pilih 1 atau 2.")
        except ValueError:
            print("Input tidak valid! Harap masukkan angka untuk metode pembayaran.")

    # Hitung total harga dan simpan transaksi
    total_harga = harga_satuan * jumlah
    transaksi = muat_data_transaksi()
    id_transaksi = str(uuid.uuid4())
    transaksi_baru = {
        'id_transaksi': id_transaksi,
        'id_pembeli': pengguna_saat_ini['id_pengguna'],
        'id_produk': id_produk,
        'nama_produk': produk_dipilih['nama_produk'].values[0],
        'jumlah': jumlah,
        'harga_satuan': harga_satuan,
        'total_harga': total_harga,
        'metode_pembayaran': metode_pembayaran,
        'status_pembayaran': 'Menunggu Pembayaran',
        'metode_pengiriman': metode_pengiriman,
        'status_pengiriman': 'Sedang Diproses',
        'tanggal_transaksi': datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }

    transaksi = pd.concat([transaksi, pd.DataFrame([transaksi_baru])], ignore_index=True)
    simpan_data_transaksi(transaksi)


    # Update stok produk
    produk.loc[produk['id_produk'] == id_produk, 'stok'] -= jumlah
    simpan_data_produk(produk)

    print("\n=== Detail Pesanan ===")
    print(f"ID Transaksi: {id_transaksi}")
    print(f"Produk: {produk_dipilih['nama_produk'].values[0]}")
    print(f"Harga Satuan: Rp. {harga_satuan:,.2f}")
    print(f"Jumlah: {jumlah}")
    print(f"Total Harga: Rp. {total_harga:,.2f}")
    print(f"Metode Pengiriman: {metode_pengiriman}")
    print(f"Metode Pembayaran: {metode_pembayaran}")
    print(f"Status Pembayaran: Menunggu Pembayaran")
    print(f"Status Pengiriman: Sedang Diproses")
    return transaksi

def lihat_status_pesanan(pengguna_saat_ini):
    if pengguna_saat_ini['peran'] != 'pembeli':
        print("Maaf, hanya pembeli yang dapat melihat status pesanan.")
        return
    
    transaksi = muat_data_transaksi()
    pesanan = transaksi[transaksi['id_pembeli'] == pengguna_saat_ini['id_pengguna']]
    
    if pesanan.empty:
        print("Anda belum memiliki pesanan.")
    else:
        print("\n=== Status Pesanan Anda ===")
        for a, pesanan_detail in pesanan.iterrows():
            print("\n--- Detail Pesanan ---")
            print(f"ID Transaksi: {pesanan_detail['id_transaksi']}")
            print(f"Produk: {pesanan_detail['nama_produk']}")
            print(f"Jumlah: {pesanan_detail['jumlah']}")
            print(f"Total Harga: Rp. {pesanan_detail['total_harga']:,.2f}")
            print(f"Metode Pengiriman: {pesanan_detail['metode_pengiriman']}")
            print(f"Status Pembayaran: {pesanan_detail['status_pembayaran']}")
            print(f"Status Pengiriman: {pesanan_detail['status_pengiriman']}")
            print(f"Tanggal Transaksi: {pesanan_detail['tanggal_transaksi']}")

def bayar_pesanan(pengguna_saat_ini):
    if pengguna_saat_ini['peran'] != 'pembeli':
        print("Maaf, hanya pembeli yang dapat melakukan pembayaran.")
        return
    
    transaksi = muat_data_transaksi()
    pesanan_menunggu = transaksi[
        (transaksi['id_pembeli'] == pengguna_saat_ini['id_pengguna']) & 
        (transaksi['status_pembayaran'] == 'Menunggu Pembayaran')
    ]
    
    if pesanan_menunggu.empty:
        print("Tidak ada pesanan yang menunggu pembayaran.")
        return
    
    print("\n=== Pesanan Menunggu Pembayaran ===")
    for _, pesanan in pesanan_menunggu.iterrows():
        print(f"ID Transaksi: {pesanan['id_transaksi']}")
        print(f"Produk: {pesanan['nama_produk']}")
        print(f"Total Harga: Rp. {pesanan['total_harga']:,.2f}")
        print("---")
    
    id_transaksi = input("Masukkan ID Transaksi yang akan dibayar: ")
    pesanan_dipilih = transaksi[transaksi['id_transaksi'] == id_transaksi]
    
    if not pesanan_dipilih.empty:
        # Update status pembayaran
        transaksi.loc[transaksi['id_transaksi'] == id_transaksi, 'status_pembayaran'] = 'Lunas'
        transaksi.loc[transaksi['id_transaksi'] == id_transaksi, 'status_pengiriman'] = 'Dikirim'
        
        simpan_data_transaksi(transaksi)
        
        print("\nPembayaran Berhasil!")
        print("Status Pesanan: Dikemas")
    else:
        print("ID Transaksi tidak valid!")

def konfirmasi_pesanan_diterima(pengguna_saat_ini):
    if pengguna_saat_ini['peran'] != 'pembeli':
        print("Maaf, hanya pembeli yang dapat mengonfirmasi pesanan diterima.")
        return

    transaksi = muat_data_transaksi()
    pesanan_dikirim = transaksi[
        (transaksi['id_pembeli'] == pengguna_saat_ini['id_pengguna']) &
        (transaksi['status_pengiriman'] == 'Dikirim')
    ]

    if pesanan_dikirim.empty:
        print("Tidak ada pesanan yang dapat dikonfirmasi.")
        return

    print("\n=== Pesanan Siap Dikonfirmasi ===")
    print(f"{'ID Transaksi':<20}{'Produk':>30}{'Tanggal Pengiriman':>30}")
    print("-" * 80)

    for _, pesanan in pesanan_dikirim.iterrows():
        print(f"{pesanan['id_transaksi']:<20}{pesanan['nama_produk']:>15}{pesanan['tanggal_transaksi']:>26}")

    while True:
        id_transaksi = input("\nMasukkan ID Transaksi yang ingin dikonfirmasi: ")
        if id_transaksi in pesanan_dikirim['id_transaksi'].values:
            transaksi.loc[transaksi['id_transaksi'] == id_transaksi, 'status_pengiriman'] = 'Diterima'
            simpan_data_transaksi(transaksi)
            print("Pesanan berhasil dikonfirmasi diterima!")
            break
        else:
            print("ID Transaksi tidak valid! Harap masukkan ID yang terdaftar.")

def pemesanan_dan_pembayaran(produk, pengguna_saat_ini):
    while True:
        print("\n=== Pemesanan dan Pembayaran ===")
        print("1. Buat Pesanan")
        print("2. Lihat Status Pesanan")
        print("3. Bayar Pesanan")
        print("4. Konfirmasi Pesanan Diterima")
        print("5. Kembali ke Menu Utama")

        pilihan = input("Pilih opsi (1-5): ")

        if pilihan == '1':
            buat_pesanan(produk, pengguna_saat_ini)
        elif pilihan == '2':
            lihat_status_pesanan(pengguna_saat_ini)
        elif pilihan == '3':
            bayar_pesanan(pengguna_saat_ini)
        elif pilihan == '4':
            konfirmasi_pesanan_diterima(pengguna_saat_ini)
        elif pilihan == '5':
            break
        else:
            print("Pilihan tidak valid!")

    return produk

def lihat_riwayat_transaksi(pengguna_saat_ini):
    print("\n=== Riwayat Transaksi ===")
    
    transaksi = muat_data_transaksi()
    if pengguna_saat_ini['peran'] == 'pembeli':
        riwayat = transaksi[transaksi['id_pembeli'] == pengguna_saat_ini['id_pengguna']]
    elif pengguna_saat_ini['peran'] == 'penjual':
        produk_penjual = muat_data_produk()[muat_data_produk()['id_penjual'] == pengguna_saat_ini['id_pengguna']]
        riwayat = transaksi[transaksi['id_produk'].isin(produk_penjual['id_produk'])]
    else:
        print("Role tidak valid!")
        return

    if riwayat.empty:
        print("Belum ada transaksi yang tercatat.")
    else:
        for _, transaksi_detail in riwayat.iterrows():
            print("\n--- Detail Transaksi ---")
            print(f"ID Transaksi: {transaksi_detail['id_transaksi']}")
            print(f"Produk: {transaksi_detail['nama_produk']}")
            print(f"Jumlah: {transaksi_detail['jumlah']}")
            print(f"Total Harga: Rp. {transaksi_detail['total_harga']:,.2f}")
            print(f"Status Pembayaran: {transaksi_detail['status_pembayaran']}")
            print(f"Status Pengiriman: {transaksi_detail['status_pengiriman']}")
            print(f"Tanggal Transaksi: {transaksi_detail['tanggal_transaksi']}")
            
def analitik_penjualan(pengguna_saat_ini):
    print("\n=== Analitik Penjualan ===")
    
    if pengguna_saat_ini['peran'] != 'penjual':
        print("Fitur ini hanya tersedia untuk pengguna dengan peran penjual.")
        return

    # Muat data
    transaksi = muat_data_transaksi()
    produk = muat_data_produk()

    produk_penjual = produk[produk['id_penjual'] == pengguna_saat_ini['id_pengguna']]
    if produk_penjual.empty:
        print("Anda belum memiliki produk yang terjual.")
        return

    transaksi_terkait = transaksi[transaksi['id_produk'].isin(produk_penjual['id_produk'])]
    if transaksi_terkait.empty:
        print("Belum ada transaksi untuk produk Anda.")
        return

    # Hitung analitik
    total_penjualan = transaksi_terkait['total_harga'].sum()
    jumlah_produk_terjual = transaksi_terkait['jumlah'].sum()
    rata_rata_transaksi = transaksi_terkait['total_harga'].mean()
    produk_terlaris = (
        transaksi_terkait.groupby('id_produk')['jumlah']
        .sum()
        .idxmax()
    )
    nama_produk_terlaris = produk_penjual[produk_penjual['id_produk'] == produk_terlaris]['nama_produk'].values[0]

    # Tampilkan hasil
    print(f"Total Penjualan: Rp. {total_penjualan:,.2f}")
    print(f"Jumlah Produk Terjual: {jumlah_produk_terjual} unit")
    print(f"Rata-rata Nilai Transaksi: Rp. {rata_rata_transaksi:,.2f}")
    print(f"Produk Terlaris: {nama_produk_terlaris}")

def tambah_ulasan(pengguna_saat_ini):
    print("\n=== Berikan Ulasan ===")
    
    # Muat data transaksi dan ulasan
    transaksi = muat_data_transaksi()
    ulasan = muat_data_ulasan()
    transaksi_selesai = transaksi[
        (transaksi['id_pembeli'] == pengguna_saat_ini['id_pengguna']) & 
        (transaksi['status_pengiriman'] == 'Diterima')
    ]
    
    if transaksi_selesai.empty:
        print("Tidak ada transaksi yang dapat diulas. Konfirmasi pesanan diterima terlebih dahulu!")
        return ulasan
    
    print("Pilih Transaksi untuk Diulas:")
    transaksi_mapping = {i: transaksi_detail for i, (_, transaksi_detail) in enumerate(transaksi_selesai.iterrows(), start=1)}

    lebar_no = 5
    lebar_id_transaksi = 36
    lebar_produk = 40
    lebar_tanggal = 20
    print(f"{'No.':<{lebar_no}}{'ID Transaksi':<{lebar_id_transaksi}}{'Produk':^{lebar_produk}}{'Tanggal Transaksi':<{lebar_tanggal}}")
    print("-" * (lebar_no + lebar_id_transaksi + lebar_produk + lebar_tanggal))

    # Menampilkan daftar transaksi
    for i, transaksi_detail in transaksi_mapping.items():
        print(f"{i:<{lebar_no}}{transaksi_detail['id_transaksi']:<{lebar_id_transaksi}}{transaksi_detail['nama_produk']:^{lebar_produk}}{transaksi_detail['tanggal_transaksi']:<{lebar_tanggal}}")
    while True:
        try:
            pilih_transaksi = int(input("Pilih nomor transaksi : "))
            if pilih_transaksi not in transaksi_mapping:
                print("Pilihan tidak valid! Harap pilih nomor transaksi yang tersedia.")
            else:
                transaksi_dipilih = transaksi_mapping[pilih_transaksi]
                break
        except ValueError:
            print("Input tidak valid! Harap masukkan angka.")

    while True:
        try:
            rating = int(input("Berikan rating (1-5): "))
            if 1 <= rating <= 5:
                break
            else:
                print("Rating harus antara 1-5!")
        except ValueError:
            print("Input tidak valid! Harap masukkan angka antara 1-5.")

    komentar = input("Berikan komentar Anda (opsional): ").strip()
    if not komentar:
        komentar = "Tidak ada komentar."

    ulasan_baru = {
        'id_ulasan': str(uuid.uuid4()),
        'id_transaksi': transaksi_dipilih['id_transaksi'],
        'id_pembeli': pengguna_saat_ini['id_pengguna'],
        'nama_pembeli': pengguna_saat_ini['nama_pengguna'],
        'id_produk': transaksi_dipilih['id_produk'],
        'nama_produk': transaksi_dipilih['nama_produk'],
        'rating': rating,
        'komentar': komentar,
        'tanggal_ulasan': datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }

    ulasan = pd.concat([ulasan, pd.DataFrame([ulasan_baru])], ignore_index=True)
    simpan_data_ulasan(ulasan)
    
    print("\nUlasan berhasil disimpan!")
    print(f"Rating: {rating}/5")
    print(f"Komentar: {komentar}")
    return ulasan
    
def lihat_ulasan(produk):
    print("\n=== Ulasan Produk ===")
    print(f"{'ID Produk':<15}{'Nama Produk':<30}")
    print("-" * 45)
    for _, produk_detail in produk[['id_produk', 'nama_produk']].iterrows():
        print(f"{produk_detail['id_produk']:<15}{produk_detail['nama_produk']:<30}")
    
    try:
        id_produk = int(input("\nMasukkan ID Produk untuk melihat ulasan: "))
        
        if id_produk not in produk['id_produk'].values:
            print("ID Produk tidak ditemukan.")
            return
        
        ulasan = muat_data_ulasan()
        # Filter ulasan untuk produk yang dipilih
        ulasan_produk = ulasan[ulasan['id_produk'] == id_produk]
        
        if ulasan_produk.empty:
            print("Belum ada ulasan untuk produk ini.")
            return
    
        rata_rating = ulasan_produk['rating'].mean()
        
        print(f"\nRating Rata-rata Produk: {rata_rating:.2f}/5")
        print(f"{'Pembeli':<20}{'Rating':<10}{'Komentar':<40}{'Tanggal':<20}")
        print("-" * 90)
        
        for _, ulasan_detail in ulasan_produk.iterrows():
            print(f"{ulasan_detail['nama_pembeli']:<20}{ulasan_detail['rating']:<10}{ulasan_detail['komentar']:<40}{ulasan_detail['tanggal_ulasan']:<20}")
    
    except ValueError:
        print("Input tidak valid! Masukkan angka.")


def buat_tawaran(produk, pengguna_saat_ini, tawaran):
    print("\n=== Buat Tawaran ===")
    tampilkan_produk_tersedia(produk)
    
    try:
        id_produk = int(input("Masukkan ID Produk yang ingin ditawar: "))
        produk_dipilih = produk[produk['id_produk'] == id_produk]
        
        if produk_dipilih.empty:
            print("Produk tidak ditemukan!")
            return tawaran
        
        print("\nProduk Dipilih:")
        print(f"{'ID Produk':<10}{'Nama Produk':<30}{'Kategori':<20}{'Harga':<15}{'Stok':<10}")
        print("-" * 90)
        for _, row in produk_dipilih.iterrows():
            print(f"{row['id_produk']:<10}{row['nama_produk']:<30}{row['kategori']:<20}{row['harga']:<15,.2f}{row['stok']:<10}")
        
        # Meminta harga tawaran
        harga_asli = produk_dipilih['harga'].values[0]
        harga_tawaran = float(input(f"\nMasukkan harga tawaran (Harga Asli: Rp. {harga_asli:,.2f}): "))
        
        if harga_tawaran >= harga_asli:
            print("Harga tawaran harus lebih rendah dari harga asli!")
            return tawaran
        
        id_tawaran = str(uuid.uuid4())
        tawaran_baru = {
            'id_tawaran': id_tawaran,
            'id_pembeli': pengguna_saat_ini['id_pengguna'],
            'nama_pembeli': pengguna_saat_ini['nama_pengguna'],
            'id_produk': id_produk,
            'nama_produk': produk_dipilih['nama_produk'].values[0],
            'harga_asli': harga_asli,
            'harga_tawaran': harga_tawaran,
            'status_tawaran': 'Menunggu'
        }
        
        tawaran = pd.concat([tawaran, pd.DataFrame([tawaran_baru])], ignore_index=True)
        simpan_data_tawaran(tawaran)
        
        print("\n=== Tawaran Setelah Penambahan ===")
        print(f"{'ID Tawaran':<40}{'ID Pembeli':<12}{'Nama Pembeli':<15}{'ID Produk':<10}{'Nama Produk':<20}{'Harga Asli':<12}{'Tawaran':<12}{'Status':<15}")
        print("-" * 140)
        for _, row in tawaran.iterrows():
            print(f"{row['id_tawaran']:<40}{row['id_pembeli']:<12}{row['nama_pembeli']:<15}{row['id_produk']:<10}{row['nama_produk']:<20}{row['harga_asli']:<12,.2f}{row['harga_tawaran']:<12,.2f}{row['status_tawaran']:<15}")
        
        print("\nTawaran berhasil dibuat!")
        return tawaran
    
    except ValueError:
        print("Input tidak valid!")
        return tawaran

def lihat_tawaran_masuk(pengguna_saat_ini, produk, tawaran):
    print("\n=== Tawaran Masuk ===")

    produk_penjual = produk[produk['id_penjual'] == pengguna_saat_ini['id_pengguna']]
    tawaran_masuk = tawaran[
        (tawaran['id_produk'].isin(produk_penjual['id_produk'])) & 
        (tawaran['status_tawaran'] == 'Menunggu')
    ]

    if tawaran_masuk.empty:
        print("Tidak ada tawaran masuk.")
    else:
        lebar_id_tawaran = 40
        lebar_nama_pembeli = 20
        lebar_nama_produk = 25
        lebar_harga_asli = 15
        lebar_harga_tawaran = 15

        print(f"{'ID Tawaran':<{lebar_id_tawaran}}{'Nama Pembeli':<{lebar_nama_pembeli}}{'Nama Produk':<{lebar_nama_produk}}{'Harga Asli':<{lebar_harga_asli}}{'Harga Tawaran':<{lebar_harga_tawaran}}")
        print("-" * (lebar_id_tawaran + lebar_nama_pembeli + lebar_nama_produk + lebar_harga_asli + lebar_harga_tawaran))

        # Menampilkan data tawaran masuk
        for _, row in tawaran_masuk.iterrows():
            print(f"{row['id_tawaran']:<{lebar_id_tawaran}}{row['nama_pembeli']:<{lebar_nama_pembeli}}{row['nama_produk']:<{lebar_nama_produk}}{row['harga_asli']:<{lebar_harga_asli}}{row['harga_tawaran']:<{lebar_harga_tawaran}}")

    return tawaran_masuk

def respon_tawaran(pengguna_saat_ini, produk, tawaran):
    print("\n=== Respon Tawaran ===")    
    tawaran_masuk = lihat_tawaran_masuk(pengguna_saat_ini, produk, tawaran)
    
    if tawaran_masuk.empty:
        return tawaran
    
    try:
        id_tawaran = input("Masukkan ID Tawaran yang akan direspon: ")
        tawaran_dipilih = tawaran[tawaran['id_tawaran'] == id_tawaran]
        
        if tawaran_dipilih.empty:
            print("ID Tawaran tidak valid!")
            return tawaran
        
        print("\nPilih Respon:")
        print("1. Terima Tawaran")
        print("2. Tolak Tawaran")
        print("3. Tawar Kembali")
        
        pilihan = input("Masukkan pilihan (1-3): ")
        
        if pilihan == '1':  
            tawaran.loc[tawaran['id_tawaran'] == id_tawaran, 'status_tawaran'] = 'Diterima'
            print("Tawaran diterima. Harga produk untuk pembeli ini adalah Rp. {:.2f}".format(
                tawaran_dipilih['harga_tawaran'].values[0]))
            
            simpan_data_tawaran(tawaran)
        
        elif pilihan == '2':  
            tawaran.loc[tawaran['id_tawaran'] == id_tawaran, 'status_tawaran'] = 'Ditolak'
            simpan_data_tawaran(tawaran)
            print("Tawaran ditolak.")
        
        elif pilihan == '3':  
            harga_baru = float(input("Masukkan harga tawaran baru: "))
            id_tawaran_baru = str(uuid.uuid4())
            tawaran_baru = {
                'id_tawaran': id_tawaran_baru,
                'id_pembeli': tawaran_dipilih['id_pembeli'].values[0],
                'nama_pembeli': tawaran_dipilih['nama_pembeli'].values[0],
                'id_produk': tawaran_dipilih['id_produk'].values[0],
                'nama_produk': tawaran_dipilih['nama_produk'].values[0],
                'harga_asli': tawaran_dipilih['harga_asli'].values[0],
                'harga_tawaran': harga_baru,
                'status_tawaran': 'Menunggu'
            }
            
            tawaran.loc[tawaran['id_tawaran'] == id_tawaran, 'status_tawaran'] = 'Ditolak'
            tawaran = pd.concat([tawaran, pd.DataFrame([tawaran_baru])], ignore_index=True)
            simpan_data_tawaran(tawaran)
            print("Tawaran baru berhasil dibuat.")
        
        else:
            print("Pilihan tidak valid!")
        
        return tawaran
    
    except ValueError:
        print("Input tidak valid!")
        return tawaran

def tawar_menawar(pengguna_saat_ini, produk):
    tawaran = muat_data_tawaran()

    while True:
        print("\n=== Menu Tawar Menawar ===")

        if pengguna_saat_ini['peran'] == 'pembeli':
            print("1. Buat Tawaran")
            print("2. Kembali ke Menu Utama")
        elif pengguna_saat_ini['peran'] == 'penjual':
            print("1. Lihat Tawaran Masuk")
            print("2. Respon Tawaran")
            print("3. Kembali ke Menu Utama")

        pilihan = input("Pilih opsi: ")

        if pengguna_saat_ini['peran'] == 'pembeli':
            if pilihan == '1':
                tawaran = buat_tawaran(produk, pengguna_saat_ini, tawaran)
            elif pilihan == '2':
                break
            else:
                print("Pilihan tidak valid!")

        elif pengguna_saat_ini['peran'] == 'penjual':
            if pilihan == '1':
                lihat_tawaran_masuk(pengguna_saat_ini, produk, tawaran)
            elif pilihan == '2':
                tawaran = respon_tawaran(pengguna_saat_ini, produk, tawaran)
            elif pilihan == '3':
                break
            else:
                print("Pilihan tidak valid!")

    return produk

def aplikasi():
    pengguna = muat_data_pengguna()
    produk = muat_data_produk()
    pengguna_saat_ini = None

    while True:
        if pengguna_saat_ini is None:
            print("\n===== Green Market =====")
            print("1. Registrasi")
            print("2. Login")
            print("3. Keluar")
            pilihan = input("Pilih opsi (1-3): ")

            if pilihan == '1':
                pengguna = registrasi_pengguna(pengguna)
            elif pilihan == '2':
                pengguna_saat_ini = login_pengguna(pengguna)
            elif pilihan == '3':
                print("Terima kasih telah menggunakan Green Market!")
                break
            else:
                print("Pilihan tidak valid!")
        else:
            if pengguna_saat_ini['peran'] == 'penjual':
                while True:
                    print("\n===== Green Market - Penjual =====")
                    print("1. Manajemen Produk")
                    print("2. Analitik Penjualan")
                    print("3. Riwayat Transaksi")
                    print("4. Tawar Menawar")
                    print("5. Keluar")
                    pilihan_menu = input("Pilih menu (1-5): ")

                    if pilihan_menu == '1':
                        produk = manajemen_produk(produk, pengguna_saat_ini)
                    elif pilihan_menu == '2':
                        analitik_penjualan(pengguna_saat_ini)
                    elif pilihan_menu == '3':
                        lihat_riwayat_transaksi(pengguna_saat_ini)
                    elif pilihan_menu == '4':
                        produk = tawar_menawar(pengguna_saat_ini,produk)
                    elif pilihan_menu == '5':
                        print("Kembali ke halaman login.")
                        pengguna_saat_ini = None
                        break
                    else:
                        print("Pilihan tidak valid!")
            elif pengguna_saat_ini['peran'] == 'pembeli':
                while True:
                    print("\n===== Green Market - Pembeli =====")
                    print("1. Pemesanan dan Pembayaran")
                    print("2. Ulasan dan Feedback")
                    print("3. Riwayat Transaksi")
                    print("4. Tawar Menawar")
                    print("5. Keluar")
                    pilihan_menu = input("Pilih menu (1-5): ")

                    if pilihan_menu == '1':
                        produk = pemesanan_dan_pembayaran(produk, pengguna_saat_ini)
                    elif pilihan_menu == '2':
                        while True:
                            print("\n=== Ulasan dan Feedback ===")
                            print("1. Berikan Ulasan")
                            print("2. Lihat Ulasan Produk")
                            print("3. Kembali ke Menu Utama")
                            pilihan_ulasan = input("Pilih opsi (1-3): ")

                            if pilihan_ulasan == '1':
                                tambah_ulasan(pengguna_saat_ini)
                            elif pilihan_ulasan == '2':
                                lihat_ulasan(produk)
                            elif pilihan_ulasan == '3':
                                break
                            else:
                                print("Pilihan tidak valid!")
                    elif pilihan_menu == '3':
                        lihat_riwayat_transaksi(pengguna_saat_ini)
                    elif pilihan_menu == '4':
                        produk = tawar_menawar(pengguna_saat_ini, produk)
                    elif pilihan_menu == '5':
                        print("Kembali ke halaman login.")
                        pengguna_saat_ini = None
                        break
                    else:
                        print("Pilihan tidak valid!")
           
if __name__ == "__main__":
    aplikasi()