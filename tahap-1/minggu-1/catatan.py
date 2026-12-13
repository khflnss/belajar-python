# Program pertama
print("Halo, dunia!")
print("Saya sedang belajar python")

# Variabel dan tipe data
nama = "Kahfi"      # string (teks)
umur = 20           # int (bilangan bulat)
tinggi = 170.5      # float (bilangan desimal)
mahasiswa = True    # boolean (True / False)

print(nama)
print(type(umur))   # menampilkan tipe data

# Operasi dasar
a = 10
b = 3

print(a + b)    # 13 (tambah)
print(a - b)    # 7 (kurang)
print(a * b)    # 30 (kali)
print(a / b)    # 3.33... (bagi)
print(a // a)   # 3 (bagi, dibulatkan ke bawah)
print(a % b)    # 1 (sisa bagi)
print(a ** b)   # 1000 (pangkat)

# Input dari pengguna
nama = input("Siapa namamu? ")
print("Halo", nama)

umur = int(input("Berapa umurmu? "))   
print("Tahun depan kamu berumur", umur + 1)