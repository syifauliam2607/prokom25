print("NIM : 2510933024")
print("Nama : Syifa Aulia Maghfirah")
print("Kelompok : 4A")
print("Asisten Pembimbing : Andre Nugraha Akbar")

# Input 4 digit terakhir NIM
nim = input("Masukkan NIM  = ")
empat_digit_nim_akhir = nim[-4:]
total_belanja = int(empat_digit_nim_akhir[:3]) * 1000
kode_membership = nim[-1:]

# Tentukan jenis membership
if int(kode_membership) == 0:
    jenis_member = "non_member"
    diskon_persen = 0
elif 1 <= int(kode_membership) <= 4:
    membership = "Silver"
    diskon_persen = 5 / 100
elif 5 <= int(kode_membership) <= 7:
    membership = "Gold"
    diskon_persen = 10 / 100
elif 8 <= int(kode_membership) <= 9:
    membership = "Platinum"
    diskon_persen = 15 / 100

# Hitung dan tampilkan besarnya diskon sesuai membership 
diskon_sesuai_membership = diskon_persen * total_belanja

# Hitung total belanja setelah diskon
setelah_diskon = total_belanja - diskon_sesuai_membership

# Metode pembayaran
metode_pembayaran = input("Masukkan metode pembayaran: ")
if metode_pembayaran == "tunai":
    biaya_tambahan = 0
elif metode_pembayaran == "qris":
    biaya_tambahan = 2500
elif metode_pembayaran == "debit":
    biaya_tambahan = 5000
else:
    print("Metode pembayaran tidak tersedia (hutang)")
    biaya_tambahan = 0

total_bayar = setelah_diskon + biaya_tambahan

print("Total belanja            = Rp", total_belanja)
print("Kode membership          = ", kode_membership)
print("Jenis membership         =", membership)
print("Total diskon             = Rp", diskon_sesuai_membership)
print("Metode pembayaran        =", metode_pembayaran)
print("Total yang harus dibayar = Rp", total_bayar)