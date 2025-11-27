nama = input("Masukkan Nama Anda: ")

print("\n Menggunakan For Loop ")
for i in range(5):
    print(f"{i+1}. {nama}")

print("\nMenggunakan While Loop")
hitung = 0 
while hitung < 5:
    print(f"{hitung+1}. {nama}")
    hitung += 1

