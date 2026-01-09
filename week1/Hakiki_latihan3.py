print("===== soal 1 =====")
stok = [12, 5, 0, 7, 20]

for s in stok:
    if s == 0:
        print("stok habis")
    elif s < 10:
        print("stok menipis")
    else:
        print("stok aman")
        
print("\n\n")
print("===== soal 2 =====")

karyawan = {"nama":"andi", "nilai_kinerja":78, "kehadiran":85}

if karyawan["nilai_kinerja"] >= 80 and karyawan["kehadiran"] >= 85:
    print("Belum Layak Promosi") 
else:
    print("Sudah Layak Promosi")

print("\n\n")
print("===== soal 3 =====")

num = 1 
while num <= 10:
    if num % 4 == 0:
        print(f"antrian {num} - pemeriksaan khusus")
    else:
        print("pemeriksaan normal")
    num += 1    
    
print("\n\n")
print("===== soal 4 =====")

nilai = [45, 67, 80, 90, 55, 72]

for n in nilai:
    if n < 60:
        print("tidak lulus")
    else:
        print("lulus") 
        
print("\n\n")
print("===== soal 5 =====")

username = True
password = True 
akun = True

if username and password and akun:
    print("login berhasil")
else:
    print("login gagal") 
    
print("\n\n")
print("===== soal 6 =====")

suhu = [28, 30, 35, 33, 26]

for s in suhu:
    if s > 32:
        print("suhu tinggi")
    elif 27 <= s <=32:
        print("suhu normal")
    else:
        print("suhu rendah")
        
print("\n\n")
print("===== soal 7 =====")

malam = False
ruangan_gelap = True

if malam or ruangan_gelap:
    print("lampu menyala")
else:
    print("lampu tidak menyala")   
    
print("\n\n")
print("===== soal 8 =====") 

absensi = {"Senin": True, "Selasa": True, "Rabu": False, "Kamis": True, "Jumat": False}
for hari, status in absensi.items():
    print(f"{hari} - {'Hadir' if status else 'Tidak Hadir'}")

print("\n\n")
print("===== soal 9 =====")

for x in range(1, 21):
    if x % 3 == 0 and x % 5 == 0:
        print(f"{x} - angka spesial")
    else:
        print(f"{x} - angka biasa")

print("\n\n")
print("===== soal 10 =====")

jumlah_produk = 1

while True:

    if jumlah_produk > 8:
        break

    if jumlah_produk % 2 == 1:
        status = "mesin aktif"
    else:
        status = "mesin pendingin"

    print(f"jumlah produksi {jumlah_produk} - {status}")

    jumlah_produk += 1