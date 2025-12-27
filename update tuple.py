# =======================
# Python - Update Tuple
# =======================
# Tuple bersifat immutable (tidak bisa diubah).
# Artinya: setelah tuple dibuat, isinya tidak bisa
# diubah, ditambah, atau dihapus secara langsung.
#
# Tapi tenang, ada beberapa workaround (akal sehat).

# =======================
# Mengubah Nilai Tuple
# =======================
# Karena tuple tidak bisa diubah langsung,
# solusinya adalah:
# 1. Ubah tuple menjadi list
# 2. Ubah datanya di list
# 3. Kembalikan lagi ke tuple
x = ("apple", "banana", "cherry")
y = list(x)        # ubah tuple ke list
y[1] = "kiwi"      # ubah isi list
x = tuple(y)       # kembalikan ke tuple

print(x)

# =======================
# Menambah Item ke Tuple
# =======================
# Tuple tidak punya method append(),
# tapi ada dua cara buat "nambah" data
# Cara 1: Convert ke list lalu append
thistuple = ("apple", "banana", "cherry")
y = list(thistuple)
y.append("orange")
thistuple = tuple(y)

print(thistuple)

# Cara 2: Gabungkan tuple dengan tuple lain
# (Tuple boleh ditambah dengan tuple)
thistuple = ("apple", "banana", "cherry")
y = ("orange",)   # koma WAJIB untuk tuple satu item
thistuple += y

print(thistuple)
# Catatan penting:
# ("orange")  -> ini STRING
# ("orange",) -> ini TUPLE

# =======================
# Menghapus Item dari Tuple
# =======================
# Tuple TIDAK bisa menghapus item secara langsung
# Tapi bisa pakai workaround:
# - Ubah ke list
# - Hapus item
# - Kembalikan ke tuple
thistuple = ("apple", "banana", "cherry")
y = list(thistuple)
y.remove("apple")
thistuple = tuple(y)

print(thistuple)

# =======================
# Menghapus Tuple Sepenuhnya
# =======================
# Gunakan keyword del untuk menghapus tuple
# dari memori
thistuple = ("apple", "banana", "cherry")
del thistuple

# print(thistuple)
# Akan error karena tuple sudah tidak ada

# tuple = data konstan, aman dari perubahan
# Kalau sering edit data → pakai list
# Tuple sering dipakai buat:
# config
# koordinat
# data hasil return function
# Workaround tuple itu sah, tapi kalau kebanyakan convert,
# berarti dari awal salah pilih tipe data