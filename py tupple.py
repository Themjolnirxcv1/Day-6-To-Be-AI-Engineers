# =======================
# Python Tuples
# =======================
# Tuple digunakan untuk menyimpan banyak data dalam satu variabel.
# Tuple adalah salah satu dari 4 tipe koleksi di Python:
# List, Tuple, Set, dan Dictionary.
#
# Ciri utama tuple:
# 1. Ordered       -> urutan data tetap
# 2. Unchangeable  -> data tidak bisa diubah setelah dibuat
# 3. Allow duplicates -> boleh ada data yang sama
#
# Tuple ditulis menggunakan tanda kurung bulat ()

# contoh membuat tuple
mytuple = ("apel", "Banana", "cherry")
print(mytuple)


# =======================
# Tuple Items
# =======================
# Item dalam tuple:
# - Memiliki urutan (ordered)
# - Tidak bisa diubah (immutable)
# - Bisa memiliki nilai duplikat
# - Memiliki index (dimulai dari 0)
# Tuple dengan nilai duplikat
thistuple = ("apple", "banana", "cherry", "apple", "cherry")
print(thistuple)

# =======================
# Panjang Tuple
# =======================
# Untuk mengetahui jumlah item dalam tuple, gunakan len()
thistuple = ("apple", "banana", "cherry")
print(len(thistuple))

# =======================
# Tuple dengan Satu Item
# =======================
# Jika hanya satu item, WAJIB pakai koma (,)
# Tanpa koma, Python menganggapnya sebagai string biasa
thistuple = ("apple",)
print(type(thistuple))  # <class 'tuple'>

thistuple = ("apple")
print(type(thistuple))  # <class 'str'>

# =======================
# Tipe Data dalam Tuple
# =======================
# Tuple bisa berisi berbagai tipe data
tuple1 = ("apple", "banana", "cherry")
tuple2 = (1, 5, 7, 9)
tuple3 = (True, False, False)
tuple4 = ("abc", 34, True, 40, "male")

# =======================
# Mengecek Tipe Data Tuple
# =======================
mytuple = ("apple", "banana", "cherry")
print(type(mytuple))  # <class 'tuple'>

# =======================
# Tuple Constructor
# =======================
# Selain pakai (), tuple juga bisa dibuat dengan fungsi tuple()
# Perhatikan tanda kurung ganda
thistuple = tuple(("apple", "banana", "cherry"))
print(thistuple)

# =======================
# Python Collections Summary
# =======================
# List      -> ordered, bisa diubah, boleh duplikat
# Tuple     -> ordered, TIDAK bisa diubah, boleh duplikat
# Set       -> tidak berurutan, tidak bisa diubah*, tidak ada duplikat
# Dictionary-> ordered (>= Python 3.7), bisa diubah, key unik
#
# *Set item tidak bisa diubah, tapi bisa ditambah/dihapus
# Tuple dipakai kalau datanya tidak boleh berubah

# Lebih aman dan sedikit lebih efisien dari list

# Cocok buat data konstan: koordinat, config, enum sederhana

# Kalau lu pengen edit data → pakai list, bukan tuple