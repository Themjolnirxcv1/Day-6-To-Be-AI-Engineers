# =======================
# Akses Item Tuple
# =======================
# Item tuple diakses menggunakan index (dimulai dari 0)
thistuple = ("apple", "banana", "cherry")
print(thistuple[1])  # banana

# =======================
# Negative Indexing
# =======================
# Index negatif dimulai dari belakang:
# -1 = item terakhir
print(thistuple[-1])  # cherry

# =======================
# Range Index (Slicing)
# =======================
# Mengambil sebagian item tuple menggunakan slicing
# Format: [start:end]
# start termasuk, end tidak termasuk
thistuple = ("apple", "banana", "cherry", "orange", "kiwi", "melon", "mango")
print(thistuple[2:5])

# Dari awal sampai index tertentu
print(thistuple[:4])

# Dari index tertentu sampai akhir
print(thistuple[2:])

# =======================
# Range dengan Index Negatif
# =======================
print(thistuple[-4:-1])

# =======================
# Mengecek Isi Tuple
# =======================
# Gunakan keyword 'in' untuk cek apakah item ada di tuple
thistuple = ("apple", "banana", "cherry")

if "apple" in thistuple:
    print("Yes, 'apple' ada di dalam tuple")
