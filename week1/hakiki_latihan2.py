print("================ soal 1 ========================")

# soal 1
nilai_ujian = 70
kehadiran_siswa = 90

status = ""

if nilai_ujian >= 75 and kehadiran_siswa > 80:
    status = "Lulus"
else:
    status = "Tidak Lulus"
    
print("Status siswa:", status)

print("\n\n")
print("================ soal 2 ========================")

# soal 2
kartu = True
pin = False

if kartu and pin:
    print("akses diterima")
else:
    print("akses ditolak")

print("\n\n")
print("================ soal 3 ========================")

# soal 3
for x in range(1, 16):
    if(x % 3 == 0):
        print(f"Angka {x} - Kelipatan 3")
    else:
        print(f"Angka {x} - Bukan Kelipatan 3")

print("\n\n")
print("================ soal 4 ========================")


# soal 4
counter = 1

while counter > 0 and counter <= 10:
    if counter % 2 == 0: # karena semua angka genap jika dibagi 2 tidak ada sisa baginya
        print(f"counter {counter} - Mesin aktif")
    else:
        print(f"counter {counter} - Mesin siaga")
    counter += 1

print("\n\n")
print("================ soal 5 ========================")

# soal 5
level = 1

while True:
    if level > 10:
        break

    if level < 5 or not (level % 2 == 0):
        print(f"{level} - sistem tidak aman")
    else:
        print(f"{level} - sistem aman")
    level += 1 #tidak ditambahkan angka 1 maka level akan tetap memiliki nilai 1 dan True akan terjadi terus tanpa melewati break