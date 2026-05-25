# 1. TIPE DATA & 2. VARIABEL
daftar_tugas = []

# ==========================================
# 9. FUNCTION (Membuat 3 Function)
# ==========================================

# Fungsi 1: Untuk menampilkan tugas
def lihat_tugas():
    print("\n--- DAFTAR TUGAS ---")
    if len(daftar_tugas) == 0:
        print("Daftar masih kosong.")
    else:
        # 8. LOOPING
        for i, tugas in enumerate(daftar_tugas):
            status = "Selesai" if tugas["status"] else "Belum Selesai"
            print(f"{i + 1}. [{status}] {tugas['nama']}")

# Fungsi 2: Untuk menambah tugas baru
def tambah_tugas():
    print("\n--- TAMBAH TUGAS ---")
    nama = input("Nama tugas: ").strip()
    # 6. LOGICAL OPERATOR & 5. COMPARISON OPERATOR
    if nama == "" or len(nama) < 3:
        print("Gagal: Input tidak valid.")
    else:
        daftar_tugas.append({"nama": nama, "status": False})
        print(f"SUKSES: Tugas '{nama}' berhasil ditambahkan.")

# Fungsi 3: Fitur Unik (Statistik & Rekomendasi)
def lihat_statistik():
    print("\n--- STATISTIK ---")
    total = len(daftar_tugas)
    if total == 0:
        print("Belum ada data.")
    else:
        selesai = 0
        for t in daftar_tugas:
            if t["status"] == True:
                selesai += 1
        # 4. OPERATOR (Hitung Persentase)
        persen = (selesai / total) * 100
        print(f"Total: {total} | Kelar: {selesai} | Progres: {persen:.0f}%")
        
        # 7. IF ELSE Bercabang (Rekomendasi)
        if persen == 100:
            print("Rekomendasi: Sempurna! Waktunya istirahat.")
        else:
            print("Rekomendasi: Tetap semangat mencicil tugas.")

# ==========================================
# 10. MENU CLI & 8. LOOPING UTAMA
# ==========================================
while True:
    print("\n=== TO DO LIST ===")
    print("1. Lihat Tugas\n2. Tambah Tugas\n3. Tandai Selesai\n4. Hapus Tugas\n5. Statistik\n6. Keluar")
    
    # 3. INPUT USER
    pilihan = input("Pilih menu: ").strip()
    
    # 7. IF ELSE (Navigasi Menu Utama)
    if pilihan == "1":
        lihat_tugas() # Memanggil Fungsi 1
            
    elif pilihan == "2":
        tambah_tugas() # Memanggil Fungsi 2
            
    elif pilihan == "3":
        print("\n--- TANDAI SELESAI ---")
        if len(daftar_tugas) == 0:
            print("Tidak ada tugas yang bisa diselesaikan.")
        else:
            lihat_tugas() # Otomatis nampilin daftar tugas dulu biar user bisa lihat nomornya
            print("-" * 20)
            try:
                nomor = int(input("Masukkan nomor tugas yang sudah selesai: "))
                if nomor > 0 and nomor <= len(daftar_tugas):
                    # Mengubah status menjadi True
                    daftar_tugas[nomor - 1]["status"] = True
                    
                    # Mengambil nama tugas yang dipilih untuk dimunculkan di teks sukses
                    nama_tugas = daftar_tugas[nomor - 1]["nama"]
                    print(f"SUKSES: [Selesai] {nama_tugas}")
                else:
                    print("Gagal: Nomor tidak ditemukan.")
            except ValueError:
                print("Gagal: Harap masukkan angka.")
                
    elif pilihan == "4":
        print("\n--- HAPUS TUGAS ---")
        if len(daftar_tugas) == 0:
            print("Tidak ada tugas yang bisa dihapus.")
        else:
            lihat_tugas() # Otomatis nampilin daftar tugas dulu sebelum dihapus
            print("-" * 20)
            try:
                nomor = int(input("Nomor tugas yang dihapus: "))
                # SINTAKS SUDAH DIPERBAIKI (Ditambahkan kata 'nomor' setelah and)
                if nomor > 0 and nomor <= len(daftar_tugas):
                    nama_terhapus = daftar_tugas[nomor - 1]["nama"]
                    daftar_tugas.pop(nomor - 1)
                    print(f"SUKSES: Menghapus tugas '{nama_terhapus}'")
                else:
                    print("Gagal: Nomor tidak ditemukan.")
            except ValueError:
                print("Gagal: Harap masukkan angka.")
                
    elif pilihan == "5":
        lihat_statistik() # Memanggil Fungsi 3
                
    elif pilihan == "6":
        print("Program selesai.")
        break
    else:
        print("Pilihan menu salah.")