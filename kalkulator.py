
import operasi

print("=== KALKULATOR SEDERHANA ===")
print("1. Penjumlahan")
print("2. Pengurangan")
print("3. Perkalian")
print("4. Pembagian")

pilihan = input("Pilih operasi (1-4): ")

angka1 = float(input("Masukkan angka pertama: "))
angka2 = float(input("Masukkan angka kedua: "))

if pilihan == "1":
    hasil = operasi.penjumlahan(angka1, angka2)
elif pilihan == "2":
    hasil = operasi.pengurangan(angka1, angka2)
elif pilihan == "3":
    hasil = operasi.perkalian(angka1, angka2)
elif pilihan == "4":
    hasil = operasi.pembagian(angka1, angka2)
else:
    hasil = "Pilihan tidak valid"

print("Hasil:", hasil)
