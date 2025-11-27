nilai = int(input("Masukkan Nilai Ujian: "))

if nilai < 0 or nilai > 100:
    print("Nilai Tidak Valid.")
elif nilai >= 70:
    print("LULUS")
elif 50 <= nilai <= 69:
    print("REMEDIAL")
else:
    print("GAGAL")