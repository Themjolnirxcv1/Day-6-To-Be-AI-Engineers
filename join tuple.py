# metode
# append(x) → nambah 1 item
# extend(iterable) → nambah banyak item
# insert(i, x) → nyelipin item
# remove(x) → hapus berdasarkan nilai
# pop(i) → hapus berdasarkan index
# sort() → urutkan
# reverse() → kebalik
# clear() → nuklir, bersih total
# copy() → bikin salinan aman

# Join Tuple
# Tuple itu versi list yang ga bisa diubah. Kaku. Tapi aman.
tuple1 = ("a", "b", "c")
tuple2 = (1, 2, 3)

tuple3 = tuple1 + tuple2
print(tuple3)

# Multiply Tuple
fruits = ("apple", "banana")
print(fruits * 3)
# Output ('apple', 'banana', 'apple', 'banana', 'apple', 'banana')

# List → fleksibel, bisa diubah, buat data yang “hidup”
# Tuple → statis, aman, buat data tetap
# Kalau lu masih pake tuple tapi isinya sering diubah, itu tanda lu salah desain.