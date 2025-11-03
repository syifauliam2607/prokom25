print("NIM : 2510933024") 
print("Nama : Syifa Aulia Maghfirah")
print("Kelompok : 4A")
print("Asisten Pembimbing : Andre Nugraha Akbar")

print("\n=== PEMESANAN TIKET BIOSKOP ===")
nim = input("Masukkan NIM anda: ")
pin_asli = nim[-4:]   # PIN = 4 digit terakhir NIM

batas_kesalahan = 3
selesai = False
while batas_kesalahan > 0 and not selesai:
    pin = input("Masukkan PIN admin bioskop (4 digit terakhir NIM): ")
    if pin != pin_asli:
        batas_kesalahan -= 1
        print(f"PIN salah! Kesempatan tersisa: {batas_kesalahan}")
        if batas_kesalahan == 0:
             break
    elif pin == pin_asli:
        while True:
            print("\n=== DAFTAR FILM BIOSKOP ===")
            print("1. Avengers   - Rp 50000")
            print("2. Frozen     - Rp 30000")
            print("3. Spiderman  - Rp 45000")
            print("4. Moana      - Rp 40000")

            pilihan = input("Pilih film (1-4): ")
            if pilihan == "1":
                judul, harga = "Avengers", 50000
            elif pilihan == "2":
                judul, harga = "Frozen", 30000
            elif pilihan == "3":
                judul, harga = "Spiderman", 45000
            elif pilihan == "4":
                judul, harga = "Moana", 40000
            else:
                print("Pilihan tidak tersedia!")
                continue

            tiket = input(f"Masukkan jumlah tiket untuk {judul}: ")
            if tiket.isdigit():
                tiket = int(tiket)
                total_harga = harga * tiket
                print("Total harga tiket: Rp", total_harga)
            else:
                print("Jumlah tiket harus berupa angka!")

            # Tanya transaksi lagi
            transaksi_ulang = input("\nApakah ingin melakukan transaksi lagi? (ya/tidak): ")
            if transaksi_ulang == "tidak":
                selesai = True
                print("Terima kasih! Pemesanan selesai.")
                break