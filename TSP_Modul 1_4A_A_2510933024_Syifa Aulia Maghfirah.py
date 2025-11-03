print("nama = Syifa Aulia Maghfirah")
print("nim = 2510933024")
print("kelompok = 4A")
print("asisten pembimbing = Andre Nugraha Akbar")

AB = 30 #kWh bulan pertama 
CD = 24 #kWh bulan kedua
print("jumlah kWh untuk bulan pertama = " , AB, "kWh")
print("jumlah kWh untuk bulan kedua = " , CD, "kWh")

BE = 1500 #Biaya energi
BB = 20000 #Biaya beban tetap/bulan
PP = 5 / 100 #Pajak penggunaan listrik/bulan
BA = 2 / 100 #Biaya administrasi/2bulan

#Hitung total pemakaian kWh dalam 2 bulan tersebut!
print("total pemakaian kWh dalam 2 bulan = " , AB + CD, "kWh")
#Hitung biaya energi yang dikeluarkan pada masing-masing bulan!
bulan_pertama, bulan_kedua = AB * BE , CD * BE
print("biaya energi bulan pertama = Rp" , bulan_pertama)
print("biaya energi bulan kedua = Rp" , bulan_kedua)
#Hitung biaya yang dikeluarkan selama 2 bulan sebelum adanya pajak dan biaya administrasi!
biaya_total_energi, biaya_bulan_beban = bulan_pertama + bulan_kedua, BB * 2
biaya_tanpa_pajak_admin = biaya_total_energi + biaya_bulan_beban
print("dua bulan tanpa pajak dan admin = Rp" , biaya_tanpa_pajak_admin)
#Hitung pajak yang dikeluarkan pada total kedua bulan! 
pajak = PP * biaya_total_energi
print("pajak yang dikeluarkan pada total kedua bulan = Rp" , pajak)
#Hitung biaya administrasi yang dikeluarkan pada total kedua bulan!
admin = (biaya_tanpa_pajak_admin + pajak) * BA
print("biaya administrasi yang dikeluarkan pada kedua bulan = Rp" , admin)
#Hitung total tagihan dari biaya yang dikeluarkan pada total kedua bulan!
total_tagihan = biaya_tanpa_pajak_admin + pajak + admin
print("total tagihan dari biaya yang dikeluarkan pada kedua bulan = Rp", total_tagihan)