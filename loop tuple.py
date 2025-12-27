# =======================
# Python - Loop Tuple
# =======================
# Loop digunakan untuk membaca setiap item di dalam tuple.
# Karena tuple bersifat ordered, urutan data tetap saat di-loop.

# =======================
# Loop dengan for
# =======================
# Cara paling sederhana dan paling sering dipakai.
# for loop akan mengambil item satu per satu dari tuple.

thistuple = ("apple", "banana", "cherry")

for x in thistuple:
    print(x)

# =======================
# Loop berdasarkan Index
# =======================
# Loop menggunakan index berguna kalau kita
# butuh posisi (index) dari setiap item.
#
# range(len(tuple)) digunakan untuk menghasilkan
# index dari 0 sampai panjang tuple - 1
thistuple = ("apple", "banana", "cherry")

for i in range(len(thistuple)):
    print(thistuple[i])

# =======================
# Loop dengan while
# =======================
# while loop digunakan jika kita ingin
# kontrol manual terhadap index.
#
# Pastikan index selalu ditambah,
# kalau tidak akan terjadi infinite loop.
thistuple = ("apple", "banana", "cherry")

i = 0
while i < len(thistuple):
    print(thistuple[i])
    i = i + 1

# for x in tuple → paling clean dan readable
# for i in range(len(tuple)) → dipakai kalau butuh index
# while → jarang dipakai, tapi penting buat logika dasar
# Di dunia nyata: 90% pakai for loop biasa