# =======================
# Python - Unpack Tuple
# =======================
# Saat kita membuat tuple dan langsung mengisi nilainya,
# itu disebut "packing".
# Packing tuple
fruits = ("apple", "banana", "cherry")

# =======================
# Unpacking Tuple
# =======================
# Unpacking adalah proses mengambil nilai dari tuple
# dan memasukkannya ke beberapa variabel sekaligus.
#
# Urutan variabel HARUS sesuai dengan urutan isi tuple.

fruits = ("apple", "banana", "cherry")

(green, yellow, red) = fruits

print(green)   # apple
print(yellow)  # banana
print(red)     # cherry
# Catatan penting:
# Jumlah variabel harus sama dengan jumlah item tuple.
# Kalau tidak sama, Python akan error,
# kecuali kita pakai tanda * (asterisk).

# =======================
# Unpacking dengan Asterisk (*)
# =======================
# Tanda * digunakan untuk menampung sisa nilai
# ke dalam satu variabel berbentuk LIST.

fruits = ("apple", "banana", "cherry", "strawberry", "raspberry")

(green, yellow, *red) = fruits

print(green)   # apple
print(yellow)  # banana
print(red)     # ['cherry', 'strawberry', 'raspberry']

# =======================
# Asterisk di Tengah
# =======================
# Jika * tidak di posisi terakhir,
# Python akan mengisi variabel lain dulu,
# lalu sisa nilainya dimasukkan ke variabel *
fruits = ("apple", "mango", "papaya", "pineapple", "cherry")

(green, *tropic, red) = fruits

print(green)    # apple
print(tropic)  # ['mango', 'papaya', 'pineapple']
print(red)      # cherry

# Unpacking bikin kode lebih ringkas dan clean
# Sering dipakai di:
# return multiple value dari function
# loop
# data processing
# *variable selalu jadi list, walaupun aslinya tuple
