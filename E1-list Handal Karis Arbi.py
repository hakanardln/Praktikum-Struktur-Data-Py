divisi = ['divisi newscasting', 'divisi diskominfotik', 'chr', 'english course', 'divisi humas']
print(divisi)

# Menampilkan semua nilai elemen list dengan perintah loop for
print("\nMenggunakan loop for:")
for d in divisi:
  print(d)

# Menampilkan semua nilai elemen list dengan perintah loop while
print("\nMenggunakan loop while:")
i=0
while i < len(divisi):
  print(divisi[i])
  i += 1

# Menampilkan nilai list dengan range 1:4 dan range 3
print(divisi[1:4])
print(divisi[:3])

# Mengubah nilai list dengan range 2:3
divisi[2:3]
print(divisi)

# Menambahkan elemen list dengan perintah append, insert, dan extend
divisi.append('Publikasi')
print("publikasi:", divisi)

divisi.insert(2, 'english devolopment')
print("english devolopment:", divisi)

divisi.extend(['divisi keamanan', 'legal'])
print("divisi keamanan:", divisi)

# Menghapus elemen list dengan perintah remove, pop, dan del
divisi.remove('chr')
print("english course:", divisi)

popped_element = divisi.pop
print("divisi diskominfotik('english course):", popped_element)
print("divisi diskominfotik", divisi)

del divisi[1]
print("kominfo:", divisi)

# Mengcopy list dengan perintah copy dan list
divisi_copy = divisi.copy()
print("divisi():", divisi.copy)

divisi_copy2 = list(divisi)
print("divisi():", divisi_copy2)

# Menggabungkan (join) list dengan perintah operator ‘+’, append, dan extend
divisi_tambahan = ['konsumsi', 'perlengkapan']
combined_list = divisi + divisi_tambahan
print("divisi konsumsi:", combined_list)

divisi.append('sponsorship')
print('sponsorship:', divisi)

divisi.extend(['acara', 'sponsor'])
print("acara, sponsor:", divisi)