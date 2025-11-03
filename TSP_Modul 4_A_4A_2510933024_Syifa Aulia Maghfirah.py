# Program Manajemen Data Artis & Band 
nim = input("masukkan nim anda: ")
xy = int(nim[-2:])

print("=== PROGRAM DATA ARTIS & BAND ===")

# Data awal sesuai soal
nama_artis = ["One Ok Rock", "Stray Kids", ".Feast", "One Direction (Reborn)", "Kendrick Lamar"]
agency = ["United Talent Agency (UTA)", "JYP Entertainment", "Rusa Record", "Syco Music", "Wasserman Music"]
asal_negara = ["Jepang", "Korea Selatan", "Indonesia", "Inggris", "USA"]
fee = [150000, 400000, 10000, 1500000, 750000]      # fee per hari (USD)
hit_single = ["Stand Out Fit In", "Maniac", "Peradaban", "What Make You Beautiful", "Humble"]
durasi = [xy + 1, xy + 2, xy + 3, xy + 2, xy + 1]  

# 1. Tampilkan daftar awal
print("\n=== DAFTAR ARTIS & BAND AWAL ===")
for i in range(len(nama_artis)):
    print(i+1, ".", nama_artis[i], "-", agency[i], "-", asal_negara[i],
          "- Fee:", fee[i], "- Durasi:", durasi[i], "hari - Hit:", hit_single[i])

# 2. Tambah artis/band baru (input)
print("\n")
nama_artis.append(input("Masukkan nama artis baru: ")) 
agency.append(input("Masukkan agency: "))
asal_negara.append(input("Masukkan asal negara: "))
fee.append(int(input("Masukkan fee: ")))
durasi.append(int(input("Masukkan durasi kontrak: ")))
hit_single.append(input("Masukkan hit single: "))

# 3. Hapus artis/band (input nama saja; semua kolom mengikuti)
hapus = input("\nMasukkan nama artis yang akan dihapus: ")
if hapus in nama_artis:
    i = nama_artis.index(hapus)
    nama_artis.remove(hapus)
    agency.remove(agency[i])
    asal_negara.remove(asal_negara[i])
    fee.remove(fee[i])
    durasi.remove(durasi[i])
    print("Artis/band", hapus, "berhasil dihapus.")
else:
    print("Nama artis/band tidak ditemukan. Tidak ada yang dihapus.")

# 4. Ubah Fee & Durasi untuk artis tertentu (input)
ubah = input("\nMasukkan nama artis yang ingin diubah fee/durasinya (kosongkan jika tidak): ")
if ubah != "":
    if ubah in nama_artis:
        idx = nama_artis.index(ubah)
        fee_baru = int(input("Masukkan Fee baru per hari (USD): "))
        durasi_baru = int(input("Masukkan Durasi kontrak baru (hari): "))
        fee[idx] = fee_baru
        durasi[idx] = durasi_baru
        print("Data", ubah, "telah diperbarui.")
else:
    print("Nama artis tidak ditemukan. Tidak ada perubahan.")

# 5. Hitung total estimasi biaya kontrak (Fee × Durasi)
total_biaya = 0 
for i in range(len(fee)): 
    total_biaya += fee[i] * durasi[i]

# 6. Hitung rata-rata Fee (biaya tampil)
rata_fee = sum(fee) / len(fee)

# 7. Hitung pendapatan bersih setelah pajak:
total_bersih = 0
for i in range(len(fee)):
    if asal_negara[i].lower() == "indonesia":
        pajak = 0.08
    else:
        pajak = 0.18
    total_bersih += (fee[i] * durasi[i]) * (1 - pajak)

# 8. Tampilkan daftar akhir & hasil perhitungan
print("\n=== DAFTAR ARTIS & BAND SETELAH PERUBAHAN ===")
for i in range(len(nama_artis)):
    print(i+1, ".", nama_artis[i], "-", agency[i], "-", asal_negara[i],
          "- Fee:", fee[i], "- Durasi:", durasi[i], "hari - Hit:", hit_single[i])

print("\n=== LAPORAN KEUANGAN ===")
print("Total estimasi biaya kontrak seluruh artis: $", total_biaya)
print("Rata-rata Fee (per hari): $", rata_fee)
print("Total pendapatan bersih setelah pajak: $", total_bersih)

print("\nSelesai.")