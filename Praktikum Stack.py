class Stack:
    def __init__(self):
        self.buku = []
    def push(self, simpan):
      if simpan not in self.buku:
        self.buku.append(simpan)
        return True
      else:
        return False
    def pop(self):
      if len(self.buku) <= 0:
          return ("Tidak ada elemen di stack")
      else:
          return self.buku.pop()
    def check(self):
      if len(self.buku) <= 0:
          return ("Tidak ada elemen di stack")
      else:
          return self.buku ("Elemen ada di stack")

objek_stack = Stack()
print(objek_stack.buku)

objek_stack.push("Buku Bahasa Inggris")
print(objek_stack.buku)
objek_stack.push("Buku Bahasa Indonesia")
print(objek_stack.buku)
objek_stack.push("Buku Bahasa Korea")
print(objek_stack.buku)
objek_stack.push("Buku Bahasa Jepang")
print(objek_stack.buku)
objek_stack.push("Buku Bahasa Arab")
print(objek_stack.buku)

print("\nMengambil buku satu per satu dari tumpukan hingga kosong")
objek_stack.pop()
print(objek_stack.pop())
print("Buku Setelah Diambil ke-1:", objek_stack.buku)

print(objek_stack.pop())
print("Buku Setelah Diambil ke-2:", objek_stack.buku)

print(objek_stack.pop())
print("Buku Setelah Diambil ke-3:", objek_stack.buku)

print(objek_stack.pop())
print("Buku Setelah Diambil ke-4:", objek_stack.buku)

print(objek_stack.pop())
print(objek_stack.buku)

print("\nFungsi untuk memeriksa apakah tumpukan buku masih memiliki buku yang tersisa")
print(objek_stack.check())

print("\nTambahkan buku berjudul Struktur Data dan Agoritma Dasar ke dalam tumpukan")
objek_stack.push("Buku Struktur Data dan Algoritma")
print(objek_stack.buku)

print("\nBuat fungsi baru untuk seluruh elemen buku dengan menggunakan for")
for x in objek_stack.buku:
  print(x)